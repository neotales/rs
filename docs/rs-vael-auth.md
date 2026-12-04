# Planned Repository: `rs-vael-auth`

Extract the framework-independent authentication crates currently prototyped inside [`rs-laravel`](https://github.com/neotales/rs-laravel) into a dedicated Layer 2 repository `neotales/rs-vael-auth`.

## Context

The `rs-laravel` proof of concept validated porting Vaelspire authentication onto `neotales-dbapi` `0.0.0-alpha.2` with zero `sqlx`. Right now, `laravel/` holds both the `laravel-rust` integration crate (`auth/`) and four framework-agnostic auth crates (`auth-core/`, `auth-engine/`, `auth-store-sqlite/`, `auth-store-postgres/`).

Moving those four crates into `rs-vael-auth` makes Vael authentication reusable across any Rust service, CLI, worker, or web framework, while letting `rs-laravel` depend on `rs-vael-auth` the same way `neotales-laravel-dbapi` depends on `rs-db`.

## Proposed repository layout

Follow the conventions in [AGENTS.md](../AGENTS.md) and [README.STYLE.md](../README.STYLE.md):

- Repository: `neotales/rs-vael-auth` (cloned to `~/work/rs/vael-auth`, default branch `dev`)
- Virtual Cargo workspace at repo root with top-level package directories:
  - `core/` (`vael-auth-core` or `neotales-vael-auth-core`): storage-independent entities, errors, RBAC/membership models, privacy utilities, `AuthStore` trait
  - `engine/` (`vael-auth-engine` or `neotales-vael-auth-engine`): workflows, Argon2id + bcrypt verification, BLAKE3 keyed digests, sessions, MFA, passkeys, API keys, RBAC, transactional audits
  - `store-sqlite/` (`vael-auth-store-sqlite` or `neotales-vael-auth-store-sqlite`): SQLite `AuthStore` over `neotales-dbapi-sqlite` and `neotales-migration-sqlite`
  - `store-postgres/` (`vael-auth-store-postgres` or `neotales-vael-auth-store-postgres`): PostgreSQL `AuthStore` over `neotales-dbapi-postgres` and `neotales-migration-postgres`
- Shared initial version `0.0.0-alpha.0`, Rust toolchain and MSRV `1.100`, `edition = "2024"`, `authors = ["x0craft"]`, MIT license.
- No dependency on `laravel-rust`, `axum`, `actix`, or `sqlx`.

## Technical details to preserve from the `rs-laravel` POC

- **Additive `mfa` feature API**: Keep `FinishedSignIn` and `IntoFinishedSignIn` (from `auth-engine`) so downstream workspaces mixing `mfa` and non-`mfa` consumers compile cleanly under Cargo feature unification.
- **Role and permission hooks**: Keep `AuthStore::has_role` and `AuthStore::has_permission` implemented by both SQLite and PostgreSQL stores so Layer 3 adapters can implement framework `Authorizable` gates without raw SQL.
- **SQLite pool sharing**: Keep `open_memory` and `SharedSqlitePool` constructors so host applications or framework `DbapiManager` pools can share one connection pool with the auth store.
- **Net-new migration safety**: Keep `neotales-migration-*` ledger ownership checks that refuse to adopt pre-existing unowned tables.
- **Build and supply-chain notes**:
  - Keep `passkey` (`webauthn-rs 0.5.5`, `MPL-2.0`, requires OpenSSL headers) opt-in and excluded from generic `--all-features` cross-OS jobs.
  - Keep `testcontainers 0.28.0` restricted to `store-postgres` `[dev-dependencies]` and mirror the two dev-only ignores (`RUSTSEC-2026-0440` for `astral-tokio-tar` and `RUSTSEC-2026-0543` for `chrono` via `serde_with`) in `deny.toml` and `.github/workflows/audit.yml`.

## Integration with `rs-laravel` after extraction

Once `rs-vael-auth` exists and publishes or shares its crates:

1. Remove `auth-core/`, `auth-engine/`, `auth-store-sqlite/`, and `auth-store-postgres/` from `rs-laravel`.
2. Update `rs-laravel/auth` (`neotales-laravel-auth`) to depend on the `rs-vael-auth` crates.
3. Keep `rs-laravel` strictly at Layer 3: `dbapi/`, `auth/`, and future `laravel-rust` adapters for `rs-vael-cache`, `rs-vael-config`, and `rs-vael-vaults`.
