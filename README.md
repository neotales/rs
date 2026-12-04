# neotales/rs

Workspace root, shared standards, release scripts, and cross-repository tracking for all `neotales/rs-*` Rust repositories.

## Repository layout

Subfolders inside this directory are separate git clones and are ignored by default in [`.gitignore`](.gitignore). Only shared root files, [`docs/`](docs/vael-layering.md), and [`tools/`](tools/audit-deps.py) are tracked here.

## Documentation and standards

- [Repository conventions and layout rules](AGENTS.md)
- [Crate README style guide](README.STYLE.md)
- [Vael multi-layer crate architecture (`docs/vael-layering.md`)](docs/vael-layering.md)
- [Planned `rs-vael-auth` repository (`docs/rs-vael-auth.md`)](docs/rs-vael-auth.md)
- [Repository and crate inventory (`REPOS.md`)](REPOS.md)
- [Shared dependencies and audit status (`DEPENDENCIES.md`)](DEPENDENCIES.md)

## Release and audit tools

- [`publish.sh`](publish.sh): Manual first publish (`0.0.0-alpha.0`) using an `age`-encrypted crates.io token at `/mnt/vault/cargo_token` and `~/.config/age/atlas.key`.
- [`trust-publish.sh`](trust-publish.sh): Registers GitHub OIDC trusted publishing on crates.io for a crate and repository (`release.yml`, empty environment), using the same encrypted token and `age` identity.
- [`tools/audit-deps.py`](tools/audit-deps.py): Audits `zeroize`, `neotales-*` crate versions, and shared dependency drift across all local `rs-*` clones, and regenerates [`REPOS.md`](REPOS.md) and [`DEPENDENCIES.md`](DEPENDENCIES.md).

```sh
python3 tools/audit-deps.py --write-docs --check
```
