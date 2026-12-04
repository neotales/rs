# Vael Multi-Layer Crate Architecture

Keep applications decoupled from any single web framework by splitting crates into three strict layers.

## Three layers

```mermaid
flowchart TD
    APP["Applications<br/>Vael services, web apps, CLIs, workers"]
    L3["Layer 3: Framework Integration Crates<br/>rs-laravel (neotales-laravel-dbapi, neotales-laravel-auth, ...)"]
    L2["Layer 2: Mid-Level Reusable Modules (rs-vael-*)<br/>rs-vael-auth, rs-vael-cache, rs-vael-config, rs-vael-vaults"]
    L1["Layer 1: Foundation Crates (rs-*)<br/>rs-db, rs-config, rs-dotenv, rs-env, rs-vaults, rs-age, rs-keepass, rs-x509, rs-ssh, rs-retry"]

    APP --> L3
    APP --> L2
    L3 --> L2
    L3 --> L1
    L2 --> L1
```

Dependencies flow downward only:

### Layer 1: Foundation crates (`rs-*`)

Low-level, protocol- and format-focused crates with zero opinion about application structure or HTTP frameworks. Existing repositories in this layer include `rs-db` (`neotales-dbapi*`, `neotales-migration*`), `rs-config`, `rs-dotenv`, `rs-env`, `rs-vaults`, `rs-age`, `rs-keepass`, `rs-x509`, `rs-ssh`, `rs-retry`, `rs-exec`, `rs-gotmpl`, `rs-args`, `rs-docker`, and `rs-ospm`.

### Layer 2: Mid-level application modules (`rs-vael-*`)

Reusable, framework-independent components composed from Layer 1 crates. These modules provide opinionated mid-level building blocks for `vael-*` applications and any other Rust application without pulling in `laravel-rust`, `axum`, or another web framework:

| Planned Repo | Role | Built On (Layer 1) |
| --- | --- | --- |
| `rs-vael-auth` | Auth domain contracts, Argon2id/BLAKE3/MFA/passkey/API-key/RBAC workflows, and net-new database stores ([plan](rs-vael-auth.md)) | `neotales-dbapi`, `neotales-migration` |
| `rs-vael-cache` | Reusable caching and session storage abstractions across memory, SQL databases, and external backends | `neotales-dbapi`, `neotales-resilience` |
| `rs-vael-config` | Application configuration conventions, layered loaders, secret hooks, and schema validation | `neotales-config`, `neotales-dotenv`, `neotales-env` |
| `rs-vael-vaults` | Application-level secret resolution, rotation, and key management workflows | `neotales-vaults-*`, `neotales-age`, `neotales-keepass` |

Additional `rs-vael-*` repositories follow the same boundary: zero dependency on web frameworks.

### Layer 3: Framework adapters (such as `rs-laravel`)

Thin glue repositories that adapt Layer 1 and Layer 2 modules into one framework's conventions. In `rs-laravel`, crates register `ServiceProvider` implementations, container singletons, `RequestGuard` and `UserProvider` adapters, cookie encryption exemptions, `Router` endpoints, and environment defaults for `laravel-rust` while leaving all core logic in Layer 1 and Layer 2.

Swapping or supporting another framework (or running the same domain logic inside a CLI or background worker) requires changes only in Layer 3.

## Prototypes branch

Both `neotales/rs` and `neotales/rs-laravel` maintain a long-running orphan branch named `prototypes` with completely independent history from `dev`:

- Use `prototypes` for git submodules, cross-repo integration experiments, and POCs without cluttering `dev` history.
- Never merge `prototypes` into `dev`. Promote finished work by extracting clean crates or commits onto `dev` or a dedicated `rs-vael-*` repository.
