
This folder holds one git repo per crate group. A crate that will share a version with others
belongs in a group repo. A crate that versions alone gets its own repo.

`repo-template/` is the CI and release template. Copy it with `repo-template/eng/copy-into.sh`.
`brand/` is not a crate. The primary Neotales mark is
`https://github.com/neotales/brand/raw/main/assets/logo.png`.

Crate READMEs follow `README.STYLE.md` in this folder. Do not copy that file into a crate repo.

## Layout

A repo with one crate keeps the package at the repository root, the way `x509` does. `src/`,
`tests/`, `docs/`, and `tools/` sit next to the root `Cargo.toml`. Do not wrap that crate in
another directory.

If a repo contains more than one shippable crate, every crate gets its own top-level
directory. The repository root is a virtual Cargo workspace, not a package. For example,
`gotmpl/` and `sprig/` are sibling crate directories in `rs-gotmpl`; each has its own
`Cargo.toml`, `src/`, and crate-local tests/docs as needed. Apply this to crate groups such as
`keepass` + `keepass-platform` and `retry` + `resilience` + `resilience-http`. Do not put
them under a `crates/` directory or nest a crate inside a repeated repo-name directory.

A helper crate that is not shipped, such as `e2e`, may sit alongside the package directories.
It must not be mistaken for another shippable crate.

## Default branch

GitHub repos in this folder use `dev` as the default branch, not `main`. Push new commits to
`dev`. Do not open a `main` branch unless a published URL already depends on it.

CI runs on every branch, not only `dev`. A feature branch that does not run the checks hides
the failure until it lands. Path filters are fine. A branch filter is not.

A daily GitHub Actions cron uses an off-hour minute, `38 3 * * *` (03:38 UTC). Do not use
midnight, the top of an hour, or the same minute as another scheduled job.

`neotales/brand` keeps a `main` ref so `raw/main/assets/logo.png` keeps working for crates that
already shipped that URL. New crate READMEs still use that URL until it is deliberately changed.

## Rust version

The toolchain and the minimum supported version are Rust 1.100. Pin the toolchain file to
`1.100.0`. Set `rust-version = "1.100"` in `Cargo.toml`. Do not float CI to stable.

## Authors

Every crate sets `authors = ["x0craft"]`. Not `Neotales`, and not a URL inside angle brackets.
The licence still names both copyright holders.

Cargo has no `github` field. An unknown key is an unused-manifest warning, not a link. Angle
brackets in `authors` are an email slot. A profile URL there is not a link. The clickable profile
link is the README byline, `[x0craft](https://github.com/x0craft)`. `repository` is the crate repo,
not the profile.

## First release

The first crates.io version of a new crate is `0.0.0-alpha.0`, including a crate imported from
plab. Do not start an import at `0.0.0-alpha.1` or at `0.1.0`. That first upload is manual,
through `publish.sh`, because trusted publishing cannot create a crate. Later versions publish
from a `v*` tag.

## Versioning and internal dependencies

Cross-repo dependencies on `neotales-*` and `vaelx-*` crates use caret requirements
(`"0.0.0-alpha.N"`), never `=0.0.0-alpha.N`, so Cargo resolves upward across alpha releases on
`cargo update`. Reserve `=0.0.0-alpha.N` pins for lockstep sibling crates inside the same
workspace.

Do not treat `0.0.0` as the compatibility milestone: in Cargo semver, `^0.0.0` only matches
`0.0.0` (not `0.0.1`). Standard Cargo patch compatibility starts at `0.1.0`.

## Dependencies, ranges, and pins

Central dependency ranges, native `links` constraints, security/soundness floors, exact-pin
allowlists, and public-API `0.x` locks are tracked in `DEPENDENCY-POLICY.toml` and enforced by
`vjs tools/audit-deps.vts`:

- Use bounded multi-`0.x` ranges (`>=min, <next`) for `links` crates and verified compatible `0.x`
  crates (never speculative `<1.0`, never bare `*`).
- Keep verified security and soundness caret floors (`DEPENDENCY-POLICY.toml` `[security_floors]`);
  relax arbitrary non-security patch floors.
- Do not add external `=` pins unless explicitly allowlisted in `DEPENDENCY-POLICY.toml`
  `[exact_pins]` (workspace-internal lockstep siblings are automatically allowed).
- Run `AUDIT_CHECK=1 vjs tools/audit-deps.vts` (and `AUDIT_WRITE_DOCS=1 vjs tools/audit-deps.vts`
  after releases) from `neotales/rs` to track all repos centrally.

## Git push

`SSH_AUTH_SOCK` is unset in agent sessions. Set it before `git push` or `git fetch`:

```sh
SSH_AUTH_SOCK=/run/user/1000/ssh-agent.socket
```

Do not push with the `gh` OAuth token. That token cannot create or update `.github/workflows`
without the `workflow` scope, and GitHub rejects those pushes. Do not read private keys, and do not
fall back to `~/.ssh/id_*` files.

## Scripting

Use VaelJS (`vjs`, `.vts`) for workspace helper and automation scripts rather than Python (`python3` / `.py`), keeping thin POSIX shell wrappers only where interactive CLI flags or secrets handling require them.
