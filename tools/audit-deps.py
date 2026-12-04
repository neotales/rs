#!/usr/bin/env python3
"""Audit Rust repositories, crates, versions, and dependencies under ~/work/rs.

Generates REPOS.md and DEPENDENCIES.md (`--write-docs`) and checks for
outdated zeroize versions, exact version pins, neotales-* version lag, and
cross-repository dependency drift (`--check`).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import pathlib
import subprocess
import sys
import tomllib
import urllib.request
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFORMANCE_PREFIX = "tokio-postgres/conformance/"
DEFAULT_BRANCH = "dev"


def sparse_index_path(crate: str) -> str:
    lower = crate.lower()
    if len(lower) == 1:
        return f"1/{lower}"
    if len(lower) == 2:
        return f"2/{lower}"
    if len(lower) == 3:
        return f"3/{lower[0]}/{lower}"
    return f"{lower[:2]}/{lower[2:4]}/{lower}"


def semver_key(version: str) -> tuple[tuple[int, ...], int, str]:
    main, _, pre = version.partition("-")
    main = main.split("+")[0]
    nums = tuple(int(part) for part in main.split("."))
    is_stable = 1 if not pre else 0
    return (nums, is_stable, pre)


def fetch_sparse_latest(crate: str) -> tuple[str, str | None, str | None]:
    url = f"https://index.crates.io/{sparse_index_path(crate)}"
    req = urllib.request.Request(
        url, headers={"User-Agent": "neotales-rs-audit (https://github.com/neotales/rs)"}
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            entries = [
                json.loads(line)
                for line in resp.read().decode("utf-8").splitlines()
                if line.strip()
            ]
        active = [entry["vers"] for entry in entries if not entry.get("yanked")]
        stable = [ver for ver in active if "-" not in ver]
        latest_stable = max(stable, key=semver_key) if stable else None
        latest_any = max(active, key=semver_key) if active else None
        return crate, latest_stable, latest_any
    except Exception:
        return crate, None, None


def git_info(repo: pathlib.Path) -> tuple[str, str, str]:
    def run(args: list[str]) -> str:
        try:
            return subprocess.check_output(
                ["git", "-C", str(repo), *args],
                text=True,
                stderr=subprocess.DEVNULL,
            ).strip()
        except Exception:
            return ""

    branch = run(["rev-parse", "--abbrev-ref", "HEAD"]) or DEFAULT_BRANCH
    remote = run(["remote", "get-url", "origin"])
    head = run(["rev-parse", "--short", "HEAD"])
    return branch, remote, head


def github_https_url(remote: str, fallback_name: str) -> str:
    if remote.startswith("git@github.com:"):
        slug = remote.removeprefix("git@github.com:").removesuffix(".git")
        return f"https://github.com/{slug}"
    if remote.startswith("https://github.com/"):
        return remote.removesuffix(".git")
    return f"https://github.com/neotales/{fallback_name}"


def resolve_ws_field(pkg_val: object, ws_pkg: dict[str, object]) -> object:
    if isinstance(pkg_val, dict) and pkg_val.get("workspace"):
        return ws_pkg
    return None


def load_workspace_info() -> tuple[list[dict[str, object]], dict[str, list[dict[str, object]]], dict[str, dict[str, set[str]]]]:
    repos: list[dict[str, object]] = []
    declared: dict[str, list[dict[str, object]]] = defaultdict(list)
    lock_versions: dict[str, dict[str, set[str]]] = defaultdict(lambda: defaultdict(set))

    for child in sorted(ROOT.iterdir()):
        if not child.is_dir() or child.name.startswith(".") or child.name == "tools":
            continue
        if not (child / ".git").exists():
            continue

        branch, remote, head = git_info(child)
        gh_url = github_https_url(remote, f"rs-{child.name}")
        gh_name = gh_url.rstrip("/").split("/")[-1]

        root_manifest = child / "Cargo.toml"
        if not root_manifest.exists():
            repos.append(
                {
                    "dir": child.name,
                    "github_name": gh_name,
                    "github_url": gh_url,
                    "branch": branch,
                    "head": head,
                    "description": "CI, supply-chain policy, and workflow template copied into neotales Rust repositories.",
                    "crates": [],
                    "versions": [],
                    "zeroize_lock": [],
                    "is_template": True,
                }
            )
            continue

        root_data = tomllib.loads(root_manifest.read_text(encoding="utf-8"))
        ws_pkg = root_data.get("workspace", {}).get("package", {})

        crates: list[dict[str, object]] = []
        versions: set[str] = set()

        for manifest in sorted(child.rglob("Cargo.toml")):
            if "target" in manifest.parts:
                continue
            rel = str(manifest.relative_to(child))
            data = tomllib.loads(manifest.read_text(encoding="utf-8"))

            def record_deps(section: str, tbl: object, rel_path: str = rel) -> None:
                if not isinstance(tbl, dict):
                    return
                for name, spec in tbl.items():
                    if isinstance(spec, str):
                        declared[name].append(
                            {
                                "repo": child.name,
                                "manifest": rel_path,
                                "section": section,
                                "req": spec,
                                "exact": spec.startswith("="),
                                "path": None,
                            }
                        )
                    elif isinstance(spec, dict):
                        if spec.get("workspace"):
                            continue
                        pkg = spec.get("package", name)
                        ver = spec.get("version")
                        path = spec.get("path")
                        if ver is None and path is None:
                            continue
                        declared[pkg].append(
                            {
                                "repo": child.name,
                                "manifest": rel_path,
                                "section": section,
                                "req": ver or f"path:{path}",
                                "exact": isinstance(ver, str) and ver.startswith("="),
                                "path": path,
                            }
                        )

            record_deps("workspace.dependencies", data.get("workspace", {}).get("dependencies"))
            for sec in ("dependencies", "dev-dependencies", "build-dependencies"):
                record_deps(sec, data.get(sec))
            for tgt, tdata in data.get("target", {}).items():
                for sec in ("dependencies", "dev-dependencies", "build-dependencies"):
                    record_deps(f"target.{tgt}.{sec}", tdata.get(sec))

            pkg = data.get("package")
            if not isinstance(pkg, dict) or "name" not in pkg:
                continue

            publish_flag = pkg.get("publish")
            publishable = publish_flag is None or publish_flag != []

            ver = pkg.get("version")
            if isinstance(ver, dict) and ver.get("workspace"):
                ver = ws_pkg.get("version")
            ver_str = ver if isinstance(ver, str) else "unknown"

            desc = pkg.get("description")
            if isinstance(desc, dict) and desc.get("workspace"):
                desc = ws_pkg.get("description")
            desc_str = desc if isinstance(desc, str) else ""

            rust_ver = pkg.get("rust-version")
            if isinstance(rust_ver, dict) and rust_ver.get("workspace"):
                rust_ver = ws_pkg.get("rust-version")
            rust_ver_str = rust_ver if isinstance(rust_ver, str) else ""

            if publishable:
                versions.add(ver_str)

            crate_dir = str(manifest.parent.relative_to(child))
            if crate_dir == ".":
                crate_dir = "."

            internal_deps: list[str] = []
            for sec in ("dependencies",):
                tbl = data.get(sec, {})
                if isinstance(tbl, dict):
                    for dep_key, dep_val in tbl.items():
                        dep_pkg = dep_val.get("package", dep_key) if isinstance(dep_val, dict) else dep_key
                        if str(dep_pkg).startswith("neotales-"):
                            internal_deps.append(str(dep_pkg))

            crates.append(
                {
                    "name": pkg["name"],
                    "dir": crate_dir,
                    "version": ver_str,
                    "rust_version": rust_ver_str,
                    "publishable": publishable,
                    "description": desc_str,
                    "neotales_deps": sorted(set(internal_deps)),
                }
            )

        lock_file = child / "Cargo.lock"
        if lock_file.exists():
            ldata = tomllib.loads(lock_file.read_text(encoding="utf-8"))
            for lpkg in ldata.get("package", []):
                if "source" in lpkg:
                    lock_versions[lpkg["name"]][child.name].add(lpkg["version"])

        pub_crates = [c for c in crates if c["publishable"]]
        repo_desc = ""
        if len(pub_crates) == 1:
            repo_desc = str(pub_crates[0]["description"])
        elif pub_crates:
            ws_desc = ws_pkg.get("description") if isinstance(ws_pkg, dict) else None
            if isinstance(ws_desc, str) and ws_desc:
                repo_desc = ws_desc
            else:
                names = ", ".join(f"`{c['name']}`" for c in pub_crates[:4])
                more = f", and {len(pub_crates) - 4} more" if len(pub_crates) > 4 else ""
                repo_desc = f"Multi-crate workspace containing {names}{more}."

        repos.append(
            {
                "dir": child.name,
                "github_name": gh_name,
                "github_url": gh_url,
                "branch": branch,
                "head": head,
                "description": repo_desc,
                "crates": crates,
                "versions": sorted(versions),
                "zeroize_lock": sorted(lock_versions.get("zeroize", {}).get(child.name, set())),
                "is_template": False,
            }
        )

    return repos, declared, lock_versions


def fetch_all_metadata(
    repos: list[dict[str, object]], declared: dict[str, list[dict[str, object]]], offline: bool
) -> dict[str, tuple[str | None, str | None]]:
    if offline:
        return {}
    names: set[str] = set(declared.keys())
    for repo in repos:
        for crate in repo["crates"]:  # type: ignore[index]
            if crate["publishable"]:
                names.add(str(crate["name"]))
    names.add("zeroize")
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as pool:
        return {name: (ls, la) for name, ls, la in pool.map(fetch_sparse_latest, sorted(names))}


def render_repos_md(
    repos: list[dict[str, object]], registry: dict[str, tuple[str | None, str | None]]
) -> str:
    lines = [
        "# Repository and Crate Inventory",
        "",
        "Generated from local repository checkouts by [`tools/audit-deps.py`](tools/audit-deps.py).",
        "",
        "## Repositories",
        "",
        "| Local Dir | GitHub Repo | Crates | Local Version | crates.io | `zeroize` (`Cargo.lock`) | Description |",
        "| --- | --- | ---: | --- | --- | --- | --- |",
    ]

    for repo in repos:
        if repo["is_template"]:
            lines.append(
                f"| `{repo['dir']}/` | [{repo['github_name']}]({repo['github_url']}) | 0 | template | n/a | n/a | {repo['description']} |"
            )
            continue

        pub_crates = [
            c for c in repo["crates"] if c["publishable"] and str(c["name"]).startswith("neotales-")  # type: ignore[index]
        ] or [c for c in repo["crates"] if c["publishable"]]  # type: ignore[index]
        local_ver = ", ".join(f"`{v}`" for v in repo["versions"]) or "none"  # type: ignore[arg-type]

        sample = pub_crates[0]["name"] if pub_crates else None
        reg_ver = "unpublished"
        if sample and sample in registry:
            _, latest_any = registry[str(sample)]
            if latest_any:
                reg_ver = f"`{latest_any}`"
        elif sample and not registry:
            reg_ver = "unknown (offline)"

        zeroize_lock = ", ".join(f"`{v}`" for v in repo["zeroize_lock"]) or "-"  # type: ignore[arg-type]
        desc = str(repo["description"]).replace("|", "\\|")
        lines.append(
            f"| `{repo['dir']}/` | [{repo['github_name']}]({repo['github_url']}) | {len(pub_crates)} | {local_ver} | {reg_ver} | {zeroize_lock} | {desc} |"
        )

    lines.extend(["", "## Crates by Repository", ""])

    for repo in repos:
        if repo["is_template"]:
            continue
        lines.append(
            f"### [{repo['github_name']}]({repo['github_url']}) (`{repo['dir']}/`, branch `{repo['branch']}`, `{repo['head']}`)"
        )
        lines.append("")
        lines.append("| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |")
        lines.append("| --- | --- | --- | --- | --- | --- | --- |")

        for crate in repo["crates"]:  # type: ignore[index]
            cname = str(crate["name"])
            cdir = f"`{crate['dir']}`"
            cver = f"`{crate['version']}`"
            desc = str(crate["description"]).replace("|", "\\|") or "-"
            internal = ", ".join(f"`{d}`" for d in crate["neotales_deps"]) or "-"

            if not crate["publishable"] or not cname.startswith("neotales-"):
                lines.append(f"| `{cname}` | {cdir} | {cver} (`publish = false`) | - | - | {desc} | {internal} |")
                continue

            latest_any = registry.get(cname, (None, None))[1] if registry else None
            if latest_any:
                crates_cell = f"[`{latest_any}`](https://crates.io/crates/{cname})"
                docs_cell = f"[docs.rs](https://docs.rs/{cname})"
            else:
                crates_cell = "unpublished"
                docs_cell = "-"
            lines.append(f"| `{cname}` | {cdir} | {cver} | {crates_cell} | {docs_cell} | {desc} | {internal} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def render_dependencies_md(
    repos: list[dict[str, object]],
    declared: dict[str, list[dict[str, object]]],
    lock_versions: dict[str, dict[str, set[str]]],
    registry: dict[str, tuple[str | None, str | None]],
) -> str:
    zeroize_latest = registry.get("zeroize", (None, None))[0] or "unknown"
    lines = [
        "# Shared Dependencies and Audit Status",
        "",
        "Generated from workspace manifests and `Cargo.lock` files by [`tools/audit-deps.py`](tools/audit-deps.py).",
        "",
        f"## `zeroize` Status (latest on crates.io: `{zeroize_latest}`)",
        "",
        "| Repository | Declared Requirement | `Cargo.lock` Version |",
        "| --- | --- | --- |",
    ]

    z_by_repo: dict[str, set[str]] = defaultdict(set)
    for entry in declared.get("zeroize", []):
        z_by_repo[str(entry["repo"])].add(str(entry["req"]))

    all_z_repos = sorted(set(z_by_repo.keys()) | set(lock_versions.get("zeroize", {}).keys()))
    for rname in all_z_repos:
        decl = ", ".join(f"`{r}`" for r in sorted(z_by_repo.get(rname, set()))) or "(transitive)"
        locked = ", ".join(f"`{v}`" for v in sorted(lock_versions.get("zeroize", {}).get(rname, set()))) or "-"
        lines.append(f"| `{rname}` | {decl} | {locked} |")

    lines.extend(
        [
            "",
            "## Internal `neotales-*` Dependency Versions",
            "",
            "| Dependency Crate | Latest Published | Consumers and Declared Requirements |",
            "| --- | --- | --- |",
        ]
    )

    for cname in sorted(k for k in declared if k.startswith("neotales-")):
        ext_entries = [e for e in declared[cname] if e["path"] is None]
        path_entries = [e for e in declared[cname] if e["path"] is not None]
        if not ext_entries and not path_entries:
            continue
        latest_any = registry.get(cname, (None, None))[1]
        latest_cell = f"`{latest_any}`" if latest_any else "unpublished"
        by_repo: dict[str, set[str]] = defaultdict(set)
        for e in ext_entries:
            by_repo[str(e["repo"])].add(str(e["req"]))
        for e in path_entries:
            by_repo[str(e["repo"])].add(f"{e['req']} (workspace)")
        summary = "; ".join(f"`{r}`: {', '.join(sorted(vs))}" for r, vs in sorted(by_repo.items()))
        lines.append(f"| `{cname}` | {latest_cell} | {summary} |")

    lines.extend(
        [
            "",
            "## Shared External Dependencies (2 or more repos)",
            "",
            "| Crate | Latest Stable | Declared Across Repos | `Cargo.lock` Versions Across Repos |",
            "| --- | --- | --- | --- |",
        ]
    )

    for cname in sorted(k for k in declared if not k.startswith("neotales-")):
        entries = [e for e in declared[cname] if e["path"] is None]
        if not entries:
            continue
        repos_using = {str(e["repo"]) for e in entries}
        # Skip conformance-only multi-version noise when checking single-repo items
        if len(repos_using) < 2 and cname not in lock_versions:
            continue
        if len(repos_using) < 2:
            continue
        ls, la = registry.get(cname, (None, None))
        latest = ls or la or "-"
        decl_by_repo: dict[str, set[str]] = defaultdict(set)
        for e in entries:
            if CONFORMANCE_PREFIX in str(e["manifest"]):
                continue
            decl_by_repo[str(e["repo"])].add(str(e["req"]))
        decl_summary = "; ".join(f"`{r}`: {', '.join(sorted(vs))}" for r, vs in sorted(decl_by_repo.items()))
        lock_by_repo = lock_versions.get(cname, {})
        lock_summary = "; ".join(
            f"`{r}`: {', '.join(sorted(vs))}" for r, vs in sorted(lock_by_repo.items())
        ) or "-"
        lines.append(f"| `{cname}` | `{latest}` | {decl_summary} | {lock_summary} |")

    lines.append("")
    return "\n".join(lines)


def run_checks(
    declared: dict[str, list[dict[str, object]]],
    lock_versions: dict[str, dict[str, set[str]]],
    registry: dict[str, tuple[str | None, str | None]],
) -> int:
    issues = 0
    z_latest = registry.get("zeroize", (None, None))[0]
    print(f"[check] zeroize latest stable: {z_latest or 'unknown'}")

    for entry in declared.get("zeroize", []):
        if entry["exact"]:
            print(f"  [pin] {entry['repo']}/{entry['manifest']} has exact zeroize pin {entry['req']}")
            issues += 1

    if z_latest:
        for rname, vers in sorted(lock_versions.get("zeroize", {}).items()):
            if vers != {z_latest}:
                print(f"  [zeroize-lock] {rname} Cargo.lock has {sorted(vers)} (expected [{z_latest}])")
                issues += 1

    for cname in sorted(k for k in declared if k.startswith("neotales-")):
        latest_any = registry.get(cname, (None, None))[1]
        if not latest_any:
            continue
        for entry in declared[cname]:
            if entry["path"] is not None:
                continue
            clean = str(entry["req"]).lstrip("=^~>=< ")
            if clean != latest_any:
                print(
                    f"  [neotales-lag] {entry['repo']}/{entry['manifest']} requires {cname} {entry['req']} (latest: {latest_any})"
                )
                issues += 1

    for cname in sorted(k for k in declared if not k.startswith("neotales-")):
        entries = [
            e for e in declared[cname] if e["path"] is None and CONFORMANCE_PREFIX not in str(e["manifest"])
        ]
        repos_using = {str(e["repo"]) for e in entries}
        if len(repos_using) < 2:
            continue
        locked_set = set()
        for rname in repos_using:
            locked_set.update(lock_versions.get(cname, {}).get(rname, set()))
        if len(locked_set) > 1:
            detail = ", ".join(
                f"{r}:{sorted(lock_versions.get(cname, {}).get(r, set()))}" for r in sorted(repos_using)
            )
            print(f"  [drift] {cname}: {detail}")

    print(f"[check] total actionable issues (pins, zeroize lag, neotales lag): {issues}")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-docs", action="store_true", help="Write REPOS.md and DEPENDENCIES.md")
    parser.add_argument("--check", action="store_true", help="Run dependency consistency checks")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if --check finds issues")
    parser.add_argument("--offline", action="store_true", help="Skip crates.io sparse-index lookups")
    args = parser.parse_args()

    repos, declared, lock_versions = load_workspace_info()
    registry = fetch_all_metadata(repos, declared, args.offline)

    if args.write_docs or (not args.write_docs and not args.check):
        (ROOT / "REPOS.md").write_text(render_repos_md(repos, registry), encoding="utf-8")
        (ROOT / "DEPENDENCIES.md").write_text(
            render_dependencies_md(repos, declared, lock_versions, registry),
            encoding="utf-8",
        )
        print(f"Wrote {ROOT / 'REPOS.md'} and {ROOT / 'DEPENDENCIES.md'}")

    if args.check:
        issues = run_checks(declared, lock_versions, registry)
        if args.strict and issues > 0:
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
