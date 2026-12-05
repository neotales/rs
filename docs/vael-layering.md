# Vael Multi-Layer Crate Architecture (`neotales-*`, `vaelx-*`, `vaelx-laravel-*`, `vaelspire*`)

Keep applications decoupled from any single web framework by splitting crates into strict downward layers.

## Four-layer naming & dependency model

```mermaid
flowchart TD
    APP["Layer 4: Product Applications (vaelspire*)<br/>vaelspire-app, vaelspire-cli, SvelteKit UI"]
    L3["Layer 3: Framework Integration Modules (vaelx-laravel-*, future vaelx-axum-*)<br/>vaelx-laravel-dbapi, vaelx-laravel-config, vaelx-laravel-resilience, vaelx-laravel-auth"]
    L2["Layer 2: Application Extensions / Modules (vaelx-*)<br/>vaelx-auth (vaelx-auth-core, vaelx-auth, vaelx-auth-store-*, vaelx-auth-oidc, vaelx-auth-verify), vaelx-alerts"]
    L1["Layer 1: Foundation Primitives (neotales-* / rs-*)<br/>rs-db, rs-config, rs-dotenv, rs-env, rs-vaults, rs-age, rs-keepass, rs-x509, rs-ssh, rs-retry"]

    APP --> L3
    APP --> L2
    L3 --> L2
    L3 --> L1
    L2 --> L1
```

Dependencies flow strictly downward only:

### Layer 1: Foundation primitives (`neotales-*` / `rs-*`)

Low-level, protocol-, runtime-, and framework-agnostic primitives with zero opinion about application structure or HTTP frameworks. Existing repositories in this layer include `rs-db` (`neotales-dbapi*`, `neotales-migration*`), `rs-config`, `rs-dotenv`, `rs-env`, `rs-vaults`, `rs-age`, `rs-keepass`, `rs-x509`, `rs-ssh`, `rs-retry` (`neotales-retry`, `neotales-resilience`, `neotales-resilience-http`), `rs-exec`, `rs-gotmpl`, `rs-args`, `rs-docker`, and `rs-ospm`.

### Layer 2: Application extensions & shared modules (`vaelx-*`)

**`vaelx` = extensions/modules for applications** — reusable, framework-agnostic building blocks that make it easy to bootstrap new `vael*` applications (and third-party Rust apps) without pulling in `laravel-rust`, `axum`, `actix`, or any specific web framework:

| Planned Repo | Role | Built On (Layer 1) |
| --- | --- | --- |
| `vaelx-auth` | Auth domain contracts, Argon2id/BLAKE3/MFA/passkey/API-key/RBAC workflows, conditional per-feature migrations, DBAPI stores, OIDC IdP, and JWKS verifier ([plan](rs-vael-auth.md)) | `neotales-dbapi`, `neotales-migration` |
| `vaelx-alerts` | Multi-sink alerting router (Webhook, Slack, Discord, Teams, Gotify, ntfy, SMS, Email) | `neotales-retry`, `neotales-resilience-http` |
| `vaelx-cache` | Reusable caching and session storage abstractions across memory, SQL databases, and external backends | `neotales-dbapi`, `neotales-resilience` |
| `vaelx-config` | Application configuration conventions, layered loaders, secret hooks, and schema validation | `neotales-config`, `neotales-dotenv`, `neotales-env` |
| `vaelx-vaults` | Application-level secret resolution, rotation, and key management workflows | `neotales-vaults-*`, `neotales-age`, `neotales-keepass` |

**Hard rule:** `vaelx-*` crates MUST NOT depend on `laravel-rust` (or Axum/Actix). Callers on other frameworks use `vaelx-auth*` directly and ignore `vaelx-laravel-auth`.

### Layer 3: Framework adapters (`vaelx-laravel-*`, future `vaelx-axum-*`)

High-level framework integration modules that adapt Layer 1 (`neotales-*`) and Layer 2 (`vaelx-*`) modules into a web framework's idioms:

- **`vaelx-laravel-*`** (`vaelx-laravel-dbapi` with `neotales-dbapi` model/query-builder parity, `vaelx-laravel-config` wrapping `neotales-config`, `vaelx-laravel-resilience` wrapping `neotales-retry`/`neotales-resilience`, and `vaelx-laravel-auth` providing high-level Laravel models, guards, middleware, and relocatable routes).
- **Future `vaelx-axum-*`** (`vaelx-axum-auth`, etc.) will provide equivalent high-level Axum ergonomics over the exact same `vaelx-*` core crates.

### Layer 4: Product applications (`vaelspire*`)

Application-specific code, branding/UI (`ui/`, Obsidian Forge console), OIDC/SCIM/SAML/GDPR/Org-SSO platform wiring, and CLI (`vaelspire-app`, `vaelspire-cli`) that build on and override `vaelx-*` / `vaelx-laravel-*` as needed.

## Prototype branches

Active cross-repo experiments (`vaelspire` `prototype`, `rs-laravel` `prototypes`) use git submodules (`rs-db`, `rs-retry`, `rs-config`) and workspace paths while evolving crates together. `dev` branches never commit `.gitmodules` or `submodules/`; finished crates extract to their own repositories (`neotales/vaelx-auth`, `neotales/vaelx-laravel`, etc.) before promoting to `dev`.
