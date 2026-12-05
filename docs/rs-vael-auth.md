# Planned Repository: `vaelx-auth`

Extract the framework-independent authentication crates prototyped in [`vaelspire`](https://github.com/neotales/vaelspire) (`prototype` branch) and [`rs-laravel`](https://github.com/neotales/rs-laravel) (`prototypes` branch) into a dedicated Layer 2 repository `neotales/vaelx-auth`.

> **Naming convention:** `vaelx` stands for reusable **extensions/modules for applications** (`vaelx-*`), distinct from Layer 1 primitives (`neotales-*`), Layer 3 web framework adapters (`vaelx-laravel-*`, future `vaelx-axum-*`), and Layer 4 product apps (`vaelspire*`).

## Context

`vaelx-auth*` provides reusable authentication primitives and modules so any `vael*` application (starting with `vaelspire`) or third-party Rust service can enable authentication over `neotales-dbapi` with zero `sqlx` and **zero dependency on `laravel-rust`, `axum`, or `actix`**. People using other frameworks can depend on `vaelx-auth*` directly and ignore `vaelx-laravel-auth`.

## Proposed repository layout

Follow the conventions in [AGENTS.md](../AGENTS.md) and [README.STYLE.md](../README.STYLE.md):

- Repository: `neotales/vaelx-auth` (default branch `dev`)
- Virtual Cargo workspace at repo root with top-level package directories:
  - `core/` (`vaelx-auth-core`): storage-independent entities, errors, RBAC/membership models, privacy utilities, `AuthModules`, `AuthStore` trait, extension seams
  - `engine/` (`vaelx-auth`): workflows, Argon2id + legacy bcrypt auto-upgrade verification, BLAKE3 keyed digests, sessions, MFA, passkeys, API keys, RBAC/groups, transactional audits
  - `store-sqlite/` (`vaelx-auth-store-sqlite`): SQLite `AuthStore` over `neotales-dbapi-sqlite` and `neotales-migration-sqlite` with **modular conditional migrations**
  - `store-postgres/` (`vaelx-auth-store-postgres`): PostgreSQL `AuthStore` over `neotales-dbapi-postgres` and `neotales-migration-postgres` with **modular conditional migrations**
  - `store-mysql/` & `store-mssql/` (optional parity stores from `rs-laravel`)
  - `oidc/` (`vaelx-auth-oidc`) & `verify/` (`vaelx-auth-verify`): OIDC 1.0 / OAuth 2.0 IdP engine and zero-DB Ed25519 JWKS JWT verifier
- Shared initial version `0.0.0-alpha.0`, Rust toolchain and MSRV `1.100`, `edition = "2024"`, `#![forbid(unsafe_code)]`, MIT license.
- **Hard Rule:** Zero dependency on `laravel-rust`, `axum`, `actix`, or `sqlx`.

## Key architectural contracts

- **Conditional per-feature migrations (`neotales-dbapi` + `neotales-migration`)**: Each optional capability (`auth_core`, `auth_audit`, `auth_rbac`, `auth_groups`, `auth_api_keys`, `auth_mfa`, `auth_passkeys`, `auth_social`) is registered as its own `MigrationModule` on a shared ledger (`neotales_migrations`) with explicit `depends_on` edges. Applications only create tables for the features they enable, and enabling new features later never triggers checksum drift (`HistoryDrift`/`Modified`).
- **Additive `mfa` feature API**: Keep `FinishedSignIn` and `IntoFinishedSignIn` so mixed-feature workspaces unify cleanly.
- **Role and permission hooks**: Keep `AuthStore::has_role` and `AuthStore::has_permission` implemented across stores so Layer 3 adapters (`vaelx-laravel-auth`, future `vaelx-axum-auth`) build framework guards without raw SQL.
- **Pool sharing**: Keep `open_memory` and `SharedSqlitePool` constructors so host apps and `vaelx-laravel-dbapi`'s `DbapiManager` share one pool.
- **Build and supply-chain notes**:
  - Keep `passkey` (`webauthn-rs 0.5.5`, `MPL-2.0`, requires OpenSSL headers) opt-in.
  - Keep `testcontainers` restricted to `[dev-dependencies]`.

## Layer 3 integration (`vaelx-laravel-auth` / future `vaelx-axum-auth`)

- `vaelx-laravel-auth` adapts `vaelx-auth*` to `laravel-rust` with `VaelAuthServiceProvider`, high-level Laravel models (`VaelUser`, `UserModel`, etc.), `RequestGuard`s, middleware, and **relocatable routes** (mountable at root `/` or behind any `.prefix(...)` group).
- `vaelspire-app` and `vaelspire-cli` build on and override `vaelx-auth*` and `vaelx-laravel-*` for Vaelspire's standalone server, OIDC/SCIM/SAML endpoints, and Obsidian Forge SvelteKit console.
