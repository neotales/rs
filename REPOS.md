# Repository and Crate Inventory

Generated from local repository checkouts by [`tools/audit-deps.vts`](tools/audit-deps.vts).

## Repositories

| Local Dir | GitHub Repo | Crates | Local Version | crates.io | `zeroize` (`Cargo.lock`) | Description |
| --- | --- | ---: | --- | --- | --- | --- |
| `age/` | [rs-age](https://github.com/neotales/rs-age) | 1 | `0.1.0` | `0.1.0` | `1.9.2` | age v1 file encryption: recipients, identities, plugins, and encrypted containers |
| `args/` | [rs-args](https://github.com/neotales/rs-args) | 1 | `0.1.0` | `0.1.0` | - | Split, join, parse, and build command-line arguments, with no shell evaluation |
| `config/` | [rs-config](https://github.com/neotales/rs-config) | 2 | `0.0.0-alpha.3` | `0.0.0-alpha.3` | `1.9.2` | Multi-crate workspace containing `neotales-config`, `neotales-config-keepass`. |
| `db/` | [rs-db](https://github.com/neotales/rs-db) | 25 | `0.0.0-alpha.5`, `0.0.0` | `0.0.0-alpha.5` | `1.9.2` | Multi-crate workspace containing `neotales-dbapi`, `neotales-dbapi-clickhouse`, `neotales-dbapi-d1`, `d1-emulator-worker`, and 22 more. |
| `docker/` | [rs-docker](https://github.com/neotales/rs-docker) | 5 | `0.1.0` | `0.1.0` | `1.9.2` | Multi-crate workspace containing `neotales-docker-bake`, `neotales-docker-buildkit`, `neotales-docker-compose`, `neotales-docker`, and `neotales-oci-distribution`. |
| `dotenv/` | [rs-dotenv](https://github.com/neotales/rs-dotenv) | 1 | `0.1.0` | `0.1.0` | - | Parse, edit, and write dotenv documents with no I/O, no interpolation, and no key naming policy |
| `env/` | [rs-env](https://github.com/neotales/rs-env) | 1 | `0.0.0-alpha.2` | `0.0.0-alpha.2` | - | Environment interpolation, PATH composition, reversible shell diffs, and explicit process-environment access |
| `exec/` | [rs-exec](https://github.com/neotales/rs-exec) | 3 | `0.0.0-alpha.3` | `0.0.0-alpha.6` | - | Multi-crate workspace containing `neotales-exec`, `neotales-exec-script`, `neotales-run-script`. |
| `gotmpl/` | [rs-gotmpl](https://github.com/neotales/rs-gotmpl) | 2 | `0.0.0-alpha.0`, `0.0.0-alpha.2` | `0.0.0-alpha.2` | - | Multi-crate workspace containing `adapter`, `neotales-gotmpl`, `neotales-sprig`. |
| `keepass/` | [rs-keepass](https://github.com/neotales/rs-keepass) | 2 | `0.0.0-alpha.6` | `0.0.0-alpha.6` | `1.9.2` | Multi-crate workspace containing `neotales-keepass`, `neotales-keepass-platform`. |
| `laravel/` | [rs-laravel](https://github.com/neotales/rs-laravel) | 13 | `0.0.0-alpha.0` | unpublished | `1.9.2` | Multi-crate workspace containing `neotales-laravel-auth`, `neotales-laravel-auth-core`, `neotales-laravel-auth-engine`, `neotales-laravel-auth-store-mssql`, and 9 more. |
| `notification-sinks/` | [rs-notification-sinks](https://github.com/neotales/rs-notification-sinks) | 1 | `0.0.0-alpha.2` | `0.0.0-alpha.2` | `1.9.2` | Multi-sink notification and alerting router for Rust (Webhook, Slack, Discord, Teams, Gotify, ntfy, SMS, Email) |
| `ospm/` | [rs-ospm](https://github.com/neotales/rs-ospm) | 9 | `0.1.0`, `0.0.0` | `0.1.0` | `1.9.2` | Multi-crate workspace containing `neotales-ospm-archives`, `neotales-ospm-core`, `neotales-ospm-e2e`, `neotales-ospm-lang-tools`, and 5 more. |
| `repo-template/` | [rs-repo-template](https://github.com/neotales/rs-repo-template) | 0 | template | n/a | n/a | CI, supply-chain policy, and workflow template copied into neotales Rust repositories. |
| `retry/` | [rs-retry](https://github.com/neotales/rs-retry) | 3 | `0.0.0-alpha.1` | `0.0.0-alpha.2` | - | Multi-crate workspace containing `neotales-resilience`, `neotales-resilience-http`, `neotales-retry`. |
| `ssh/` | [rs-ssh](https://github.com/neotales/rs-ssh) | 2 | `0.1.0` | `0.1.0` | `1.9.2` | Multi-crate workspace containing `neotales-ssh`, `neotales-ssh-e2e`. |
| `vaelx-audit/` | [rs-vaelx-audit](https://github.com/neotales/rs-vaelx-audit) | 3 | `0.0.0-alpha.3` | `0.0.0-alpha.3` | `1.9.2` | Multi-crate workspace containing `vaelx-audit`, `vaelx-audit-core`, `vaelx-audit-sink-dbapi`. |
| `vaelx-auth/` | [rs-vaelx-auth](https://github.com/neotales/rs-vaelx-auth) | 12 | `0.0.0-alpha.4` | `0.0.0-alpha.4` | `1.9.2` | Multi-crate workspace containing `vaelx-auth`, `vaelx-auth-core`, `vaelx-auth-oidc`, `vaelx-auth-store-mssql`, and 8 more. |
| `vaelx-laravel-config/` | [rs-vaelx-laravel-config](https://github.com/neotales/rs-vaelx-laravel-config) | 1 | `0.0.0-alpha.3` | `0.0.0-alpha.3` | `1.9.2` | Layered neotales-config integration and hot reload for Laravel Rust |
| `vaelx-laravel-dbapi/` | [rs-vaelx-laravel-dbapi](https://github.com/neotales/rs-vaelx-laravel-dbapi) | 1 | `0.0.0-alpha.3` | `0.0.0-alpha.3` | `1.9.2` | neotales-dbapi pools, migrations, models, and zero-sqlx session/cache/queue drivers for Laravel Rust |
| `vaelx-laravel-resilience/` | [rs-vaelx-laravel-resilience](https://github.com/neotales/rs-vaelx-laravel-resilience) | 1 | `0.0.0-alpha.2` | `0.0.0-alpha.2` | `1.9.2` | Retry, backoff, circuit-breaker, bulkhead, HTTP resilience, and GCRA throttling for Laravel Rust |
| `vaults/` | [rs-vaults](https://github.com/neotales/rs-vaults) | 1 | `0.1.0` | `0.1.0` | `1.9.2` | Unified vault interfaces, registry, and opt-in secret, key, and certificate providers |
| `x509/` | [rs-x509](https://github.com/neotales/rs-x509) | 1 | `0.1.0` | `0.0.0-alpha.7` | `1.9.2` | Classical and post-quantum ML-DSA (RFC 9881) X.509 PKI and CSRs, certificate inspection, PEM, and SSH conversions |

## Crates by Repository

### [rs-age](https://github.com/neotales/rs-age) (`age/`, branch `dev`, `f0c16db`; released 2026-12-12, tag `v0.1.0`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-age` | `.` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-age) | [docs.rs](https://docs.rs/neotales-age) | age v1 file encryption: recipients, identities, plugins, and encrypted containers; 83 default / 69 no-SSH normal dependencies; 147/147 C2SP CCTV vectors | Optional `neotales-x509 ^0.1.0` (default `ssh` feature) |

### [rs-args](https://github.com/neotales/rs-args) (`args/`, branch `dev`, `d1a47d0`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-args` | `.` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-args) | [docs.rs](https://docs.rs/neotales-args) | Split, join, parse, and build command-line arguments, with no shell evaluation | - |

### [rs-config](https://github.com/neotales/rs-config) (`config/`, branch `dev`, `54d1253`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-config` | `config` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-config) | [docs.rs](https://docs.rs/neotales-config) | Process-local configuration: ordered sources merged into one immutable, typed snapshot | `neotales-dotenv`, `neotales-env` |
| `neotales-config-keepass` | `keepass` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-config-keepass) | [docs.rs](https://docs.rs/neotales-config-keepass) | KeePass KDBX configuration source for neotales-config: tree mapping, prefix filters, or explicit UUID mappings | `neotales-config`, `neotales-keepass` |

### [rs-db](https://github.com/neotales/rs-db) (`db/`, branch `dev`, `d5af0eb`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-dbapi` | `dbapi` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi) | [docs.rs](https://docs.rs/neotales-dbapi) | Driver-neutral SQL execution with asynchronous and synchronous row access | `neotales-dbapi-macros`, `neotales-resilience` |
| `neotales-dbapi-clickhouse` | `dbapi-clickhouse` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-clickhouse) | [docs.rs](https://docs.rs/neotales-dbapi-clickhouse) | Native-protocol ClickHouse provider for neotales-dbapi | `neotales-dbapi`, `neotales-klickhouse` |
| `neotales-dbapi-d1` | `dbapi-d1` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-d1) | [docs.rs](https://docs.rs/neotales-dbapi-d1) | Experimental uncertain writes and requery paging over Cloudflare D1; DBAPI operations fail closed | `neotales-dbapi` |
| `d1-emulator-worker` | `dbapi-d1/emulator/worker` | `0.0.0` (`publish = false`) | - | - | - | `neotales-dbapi`, `neotales-dbapi-d1` |
| `neotales-dbapi-libsql` | `dbapi-libsql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-libsql) | [docs.rs](https://docs.rs/neotales-dbapi-libsql) | Remote libSQL/Turso provider for neotales-dbapi | `neotales-dbapi`, `neotales-libsql` |
| `neotales-dbapi-macros` | `dbapi-macros` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-macros) | [docs.rs](https://docs.rs/neotales-dbapi-macros) | Procedural macros (FromRow, Table, and sql!) for neotales-dbapi | - |
| `neotales-dbapi-mariadb` | `dbapi-mariadb` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-mariadb) | [docs.rs](https://docs.rs/neotales-dbapi-mariadb) | MariaDB provider for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mysql` |
| `neotales-dbapi-mssql` | `dbapi-mssql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-mssql) | [docs.rs](https://docs.rs/neotales-dbapi-mssql) | SQL Server provider for neotales-dbapi backed by pure-Rust tiberius | `neotales-dbapi` |
| `neotales-dbapi-mysql` | `dbapi-mysql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-mysql) | [docs.rs](https://docs.rs/neotales-dbapi-mysql) | MySQL provider for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-tls`, `neotales-mysql-wire` |
| `neotales-dbapi-postgres` | `dbapi-postgres` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-postgres) | [docs.rs](https://docs.rs/neotales-dbapi-postgres) | PostgreSQL provider for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-tls`, `neotales-tokio-postgres` |
| `neotales-dbapi-resilience` | `dbapi-resilience` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-resilience) | [docs.rs](https://docs.rs/neotales-dbapi-resilience) | Driver-aware resilience policies, circuit breakers, bulkheads, and transaction retries for neotales-dbapi | `neotales-dbapi`, `neotales-resilience`, `neotales-retry` |
| `neotales-dbapi-sqlite` | `dbapi-sqlite` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-sqlite) | [docs.rs](https://docs.rs/neotales-dbapi-sqlite) | SQLite provider for neotales-dbapi built directly on rusqlite | `neotales-dbapi` |
| `neotales-dbapi-tls` | `dbapi-tls` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-dbapi-tls) | [docs.rs](https://docs.rs/neotales-dbapi-tls) | Pure-Rust verified TLS transport and RFC 5929 channel binding for neotales-dbapi providers | `neotales-dbapi` |
| `neotales-klickhouse` | `klickhouse` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-klickhouse) | [docs.rs](https://docs.rs/neotales-klickhouse) | Fork of klickhouse 0.16.0 used as the native ClickHouse transport for neotales-dbapi-clickhouse | - |
| `neotales-libsql` | `libsql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-libsql) | [docs.rs](https://docs.rs/neotales-libsql) | Remote-only libSQL transport fork used by neotales-dbapi-libsql | - |
| `neotales-migration` | `migration` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration) | [docs.rs](https://docs.rs/neotales-migration) | Driver-free validated SQL migration planning and orchestration | `neotales-dbapi` |
| `neotales-migration-clickhouse` | `migration-clickhouse` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-clickhouse) | [docs.rs](https://docs.rs/neotales-migration-clickhouse) | Explicit-recovery ClickHouse migrations over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-clickhouse`, `neotales-migration` |
| `neotales-migration-libsql` | `migration-libsql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-libsql) | [docs.rs](https://docs.rs/neotales-migration-libsql) | Transactional remote libSQL/Turso backend for neotales-migration | `neotales-dbapi`, `neotales-dbapi-libsql`, `neotales-migration` |
| `neotales-migration-mariadb` | `migration-mariadb` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-mariadb) | [docs.rs](https://docs.rs/neotales-migration-mariadb) | Explicit-recovery MariaDB migrations over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mariadb`, `neotales-migration` |
| `neotales-migration-mssql` | `migration-mssql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-mssql) | [docs.rs](https://docs.rs/neotales-migration-mssql) | Transactional SQL Server migrations over quiet dbapi and transaction-owned application locks | `neotales-dbapi`, `neotales-dbapi-mssql`, `neotales-migration` |
| `neotales-migration-mysql` | `migration-mysql` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-mysql) | [docs.rs](https://docs.rs/neotales-migration-mysql) | Explicit-recovery MySQL migrations over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mysql`, `neotales-migration` |
| `neotales-migration-postgres` | `migration-postgres` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-postgres) | [docs.rs](https://docs.rs/neotales-migration-postgres) | Locked transactional PostgreSQL migrations over quiet dbapi | `neotales-dbapi`, `neotales-migration` |
| `neotales-migration-sqlite` | `migration-sqlite` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-migration-sqlite) | [docs.rs](https://docs.rs/neotales-migration-sqlite) | Transactional SQLite backend for neotales-migration | `neotales-dbapi`, `neotales-dbapi-sqlite`, `neotales-migration` |
| `neotales-mysql-wire` | `mysql-wire` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-mysql-wire) | [docs.rs](https://docs.rs/neotales-mysql-wire) | Clean-room pure-Rust MySQL protocol v10 wire driver for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-tls` |
| `neotales-tokio-postgres` | `tokio-postgres` | `0.0.0-alpha.5` | [`0.0.0-alpha.5`](https://crates.io/crates/neotales-tokio-postgres) | [docs.rs](https://docs.rs/neotales-tokio-postgres) | A native, asynchronous PostgreSQL client | - |
| `neotales-tokio-postgres-conformance` | `tokio-postgres/conformance` | `0.0.0` (`publish = false`) | - | - | Runs the unmodified upstream tokio-postgres 0.7.18 tests against the quiet fork. | - |

### [rs-docker](https://github.com/neotales/rs-docker) (`docker/`, branch `dev`, `c249dc6`; released 2026-12-14, tag `v0.1.0`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-docker-bake` | `bake` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-docker-bake) | [docs.rs](https://docs.rs/neotales-docker-bake) | Normalized Docker Bake document parsing and target planning | `neotales-dotenv ^0.1`, `neotales-env ^0.1`, optional `neotales-gotmpl ^0.1`, `neotales-sprig ^0.1` |
| `neotales-docker-buildkit` | `buildkit` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-docker-buildkit) | [docs.rs](https://docs.rs/neotales-docker-buildkit) | Explicit BuildKit builder and solve contracts with an optional fixture adapter | - |
| `neotales-docker-compose` | `compose` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-docker-compose) | [docs.rs](https://docs.rs/neotales-docker-compose) | Explicit, daemon-free Compose document, safe-Rust YAML (`saphyr-parser`), planning, and runtime primitives | `neotales-dotenv ^0.1`, `neotales-env ^0.1`, optional `neotales-gotmpl ^0.1`, `neotales-sprig ^0.1` |
| `neotales-docker` | `engine` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-docker) | [docs.rs](https://docs.rs/neotales-docker) | Repository-native Docker Engine API client (`default = []`: 97 normal pkgs / 1.38 MiB stripped; optional `buildkit`, `context-archive`, `ssh`, `tls`) | Optional `neotales-docker-buildkit =0.1.0`, optional `neotales-ssh ^0.1` (dev: `neotales-x509 ^0.1`) |
| `neotales-oci-distribution` | `oci` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-oci-distribution) | [docs.rs](https://docs.rs/neotales-oci-distribution) | Transport-neutral OCI Distribution reference parsing, SHA-256/512 content digests, RFC 7231 media-type negotiation, and registry credential policy | - |

### [rs-dotenv](https://github.com/neotales/rs-dotenv) (`dotenv/`, branch `dev`, `a5f2b12`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-dotenv` | `.` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-dotenv) | [docs.rs](https://docs.rs/neotales-dotenv) | Parse, edit, and write dotenv documents with no I/O, no interpolation, and no key naming policy | - |

### [rs-env](https://github.com/neotales/rs-env) (`env/`, branch `dev`, `d59167b`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-env` | `.` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-env) | [docs.rs](https://docs.rs/neotales-env) | Environment interpolation, PATH composition, reversible shell diffs, and explicit process-environment access | - |

### [rs-exec](https://github.com/neotales/rs-exec) (`exec/`, branch `dev`, `cfc9fa8`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-exec` | `exec` | `0.0.0-alpha.3` | [`0.0.0-alpha.6`](https://crates.io/crates/neotales-exec) | [docs.rs](https://docs.rs/neotales-exec) | Run external commands and pipelines with owned, chainable builders and no shell evaluation | `neotales-args` |
| `neotales-exec-script` | `exec-script` | `0.0.0-alpha.3` | [`0.0.0-alpha.6`](https://crates.io/crates/neotales-exec-script) | [docs.rs](https://docs.rs/neotales-exec-script) | Portable command script parser and runner (.vrun) with gotmpl, sprig, env, and dotenv support | `neotales-args`, `neotales-dotenv`, `neotales-env`, `neotales-exec`, `neotales-gotmpl`, `neotales-sprig` |
| `neotales-run-script` | `run-script` | `0.0.0-alpha.3` | [`0.0.0-alpha.6`](https://crates.io/crates/neotales-run-script) | [docs.rs](https://docs.rs/neotales-run-script) | Build neotales-exec commands for 28 shell and scripting runtimes including bash, sh, node, Python, Go, .NET, and PowerShell | `neotales-exec` |

### [rs-gotmpl](https://github.com/neotales/rs-gotmpl) (`gotmpl/`, branch `dev`, `309719e`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `adapter` | `adapter` | `0.0.0-alpha.0` (`publish = false`) | - | - | Not published: the value conversion that loads neotales-sprig into neotales-gotmpl | `neotales-gotmpl`, `neotales-sprig` |
| `neotales-gotmpl` | `gotmpl` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-gotmpl) | [docs.rs](https://docs.rs/neotales-gotmpl) | Pure, safe Go text/template parsing and rendering, with the function map supplied by the caller | - |
| `neotales-sprig` | `sprig` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-sprig) | [docs.rs](https://docs.rs/neotales-sprig) | Safe, deterministic Sprig-compatible template helper functions, with no clock, randomness or filesystem access | - |

### [rs-keepass](https://github.com/neotales/rs-keepass) (`keepass/`, branch `dev`, `b44c40d`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-keepass` | `keepass` | `0.0.0-alpha.6` | [`0.0.0-alpha.6`](https://crates.io/crates/neotales-keepass) | [docs.rs](https://docs.rs/neotales-keepass) | Headless, bounded KeePass KDBX document and wire codec | - |
| `neotales-keepass-platform` | `keepass-platform` | `0.0.0-alpha.6` | [`0.0.0-alpha.6`](https://crates.io/crates/neotales-keepass-platform) | [docs.rs](https://docs.rs/neotales-keepass-platform) | Optional platform-specific memory protection adapters for neotales-keepass | `neotales-keepass` |

### [rs-laravel](https://github.com/neotales/rs-laravel) (`laravel/`, branch `prototypes`, `903e6ce`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-laravel-auth` | `auth` | `0.0.0-alpha.0` | unpublished | - | Embeddable Vael Auth for Laravel Rust over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mssql`, `neotales-dbapi-mysql`, `neotales-dbapi-postgres`, `neotales-laravel-auth-core`, `neotales-laravel-auth-engine`, `neotales-laravel-auth-store-mssql`, `neotales-laravel-auth-store-mysql`, `neotales-laravel-auth-store-postgres`, `neotales-laravel-auth-store-sqlite`, `neotales-laravel-dbapi`, `neotales-migration` |
| `neotales-laravel-auth-core` | `auth-core` | `0.0.0-alpha.0` | unpublished | - | I/O-independent authentication contracts ported from Vaelspire for Laravel Rust | - |
| `neotales-laravel-auth-engine` | `auth-engine` | `0.0.0-alpha.0` | unpublished | - | Embeddable Vaelspire authentication workflows (Argon2id, BLAKE3 sessions, MFA, Passkeys, API keys, RBAC) for Laravel Rust | `neotales-laravel-auth-core` |
| `neotales-laravel-auth-store-mssql` | `auth-store-mssql` | `0.0.0-alpha.0` | unpublished | - | SQL Server AuthStore backend over neotales-dbapi 0.0.0-alpha.2 for neotales-laravel-auth | `neotales-dbapi`, `neotales-dbapi-mssql`, `neotales-laravel-auth-core`, `neotales-migration`, `neotales-migration-mssql` |
| `neotales-laravel-auth-store-mysql` | `auth-store-mysql` | `0.0.0-alpha.0` | unpublished | - | MySQL AuthStore backend over neotales-dbapi 0.0.0-alpha.2 for neotales-laravel-auth | `neotales-dbapi`, `neotales-dbapi-mysql`, `neotales-laravel-auth-core`, `neotales-migration`, `neotales-migration-mysql` |
| `neotales-laravel-auth-store-postgres` | `auth-store-postgres` | `0.0.0-alpha.0` | unpublished | - | PostgreSQL AuthStore backend over neotales-dbapi 0.0.0-alpha.2 for neotales-laravel-auth | `neotales-dbapi`, `neotales-dbapi-postgres`, `neotales-laravel-auth-core`, `neotales-migration`, `neotales-migration-postgres` |
| `neotales-laravel-auth-store-sqlite` | `auth-store-sqlite` | `0.0.0-alpha.0` | unpublished | - | SQLite AuthStore backend over neotales-dbapi 0.0.0-alpha.2 for neotales-laravel-auth | `neotales-dbapi`, `neotales-dbapi-sqlite`, `neotales-laravel-auth-core`, `neotales-migration`, `neotales-migration-sqlite` |
| `neotales-laravel-config` | `config` | `0.0.0-alpha.0` | unpublished | - | Layered neotales-config integration and hot reload for Laravel Rust | `neotales-config`, `neotales-config-keepass` |
| `neotales-laravel-dbapi` | `dbapi` | `0.0.0-alpha.0` | unpublished | - | neotales-dbapi integration for Laravel Rust: named pools and zero-SQLx database session and cache drivers | `neotales-dbapi`, `neotales-dbapi-mariadb`, `neotales-dbapi-mssql`, `neotales-dbapi-mysql`, `neotales-dbapi-postgres`, `neotales-dbapi-sqlite`, `neotales-migration`, `neotales-migration-mariadb`, `neotales-migration-mssql`, `neotales-migration-mysql`, `neotales-migration-postgres`, `neotales-migration-sqlite` |
| `neotales-laravel-gotmpl` | `gotmpl` | `0.0.0-alpha.0` | unpublished | - | Go text/template and Sprig helper view engine for Laravel Rust | `neotales-gotmpl`, `neotales-sprig` |
| `neotales-laravel-resilience` | `resilience` | `0.0.0-alpha.0` | unpublished | - | Retry, backoff, circuit-breaker, and bulkhead policies for Laravel Rust queues and schedules | `neotales-resilience`, `neotales-retry` |
| `neotales-config` | `vendor/rs-config/config` | `0.0.0-alpha.0` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-config) | [docs.rs](https://docs.rs/neotales-config) | Process-local configuration: ordered sources merged into one immutable, typed snapshot | `neotales-dotenv`, `neotales-env` |
| `neotales-config-keepass` | `vendor/rs-config/keepass` | `0.0.0-alpha.0` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-config-keepass) | [docs.rs](https://docs.rs/neotales-config-keepass) | Opt-in KeePass KDBX configuration source: explicit entry fields mapped to explicit paths | `neotales-config`, `neotales-keepass` |

### [rs-notification-sinks](https://github.com/neotales/rs-notification-sinks) (`notification-sinks/`, branch `dev`, `6b1aff3`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-notification-sinks` | `.` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-notification-sinks) | [docs.rs](https://docs.rs/neotales-notification-sinks) | Multi-sink notification and alerting router for Rust (Webhook, Slack, Discord, Teams, Gotify, ntfy, SMS, Email) | `neotales-resilience-http`, `neotales-retry` |

### [rs-ospm](https://github.com/neotales/rs-ospm) (`ospm/`, branch `dev`, `c50916e`; released 2026-12-14, tag `v0.1.0`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-ospm-archives` | `archives` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-archives) | [docs.rs](https://docs.rs/neotales-ospm-archives) | Feature-gated MIT crate for verified archive extraction, raw HTTPS binary install, release selection, GitHub, GitLab, and Aqua recipes | `neotales-exec ^0.1`, `neotales-ospm-core =0.1.0` |
| `neotales-ospm-core` | `core` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-core) | [docs.rs](https://docs.rs/neotales-ospm-core) | Portable capability traits for operating system package managers | - |
| `neotales-ospm-e2e` | `e2e` | `0.0.0` (`publish = false`) | - | - | Containerised integration tests for the OSPM APT command-line backend | - |
| `neotales-ospm-lang-tools` | `lang-tools` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-lang-tools) | [docs.rs](https://docs.rs/neotales-ospm-lang-tools) | Feature-gated MIT programming-language tool CLI backends | `neotales-exec ^0.1`, `neotales-ospm-core =0.1.0` |
| `neotales-ospm-linux` | `linux` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-linux) | [docs.rs](https://docs.rs/neotales-ospm-linux) | Feature-gated MIT Linux package manager CLI backends and dynamic LGPL shim clients | `neotales-exec ^0.1`, `neotales-ospm-core =0.1.0` |
| `neotales-ospm-linux-shims` | `linux-shims` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-linux-shims) | [docs.rs](https://docs.rs/neotales-ospm-linux-shims) | Feature-gated LGPL C ABI shims for libapt-pkg, libalpm, librpm, and libflatpak | `neotales-ospm-core =0.1.0` |
| `neotales-ospm` | `ospm` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm) | [docs.rs](https://docs.rs/neotales-ospm) | Unified MIT facade crate over all consolidated rs-ospm backends (excluding LGPL shims) | `neotales-ospm-archives =0.1.0`, `neotales-ospm-core =0.1.0`, `neotales-ospm-lang-tools =0.1.0`, `neotales-ospm-linux =0.1.0`, `neotales-ospm-unix =0.1.0`, `neotales-ospm-windows =0.1.0` |
| `neotales-ospm-unix` | `unix` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-unix) | [docs.rs](https://docs.rs/neotales-ospm-unix) | Feature-gated MIT macOS and BSD package management CLI backends (brew, macports, freebsd-pkg, freebsd-ports, pkgin) | `neotales-exec ^0.1`, `neotales-ospm-core =0.1.0` |
| `neotales-ospm-windows` | `windows` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ospm-windows) | [docs.rs](https://docs.rs/neotales-ospm-windows) | Feature-gated MIT Windows package managers, COM API, and installer runners | `neotales-exec ^0.1`, `neotales-ospm-core =0.1.0` |

### [rs-retry](https://github.com/neotales/rs-retry) (`retry/`, branch `dev`, `ee9fe57`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-resilience` | `resilience` | `0.0.0-alpha.1` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-resilience) | [docs.rs](https://docs.rs/neotales-resilience) | A policy pipeline for timeouts, retries, circuit breakers, and load shedding, with no runtime | `neotales-retry` |
| `neotales-resilience-http` | `resilience-http` | `0.0.0-alpha.1` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-resilience-http) | [docs.rs](https://docs.rs/neotales-resilience-http) | HTTP classification and replay checks for neotales-resilience | - |
| `neotales-retry` | `retry` | `0.0.0-alpha.1` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-retry) | [docs.rs](https://docs.rs/neotales-retry) | An immutable retry policy with fixed, exponential, and jittered backoff, and no runtime | - |

### [rs-ssh](https://github.com/neotales/rs-ssh) (`ssh/`, branch `dev`, `591e219`; released 2026-12-13, tag `v0.1.0`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-ssh` | `.` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-ssh) | [docs.rs](https://docs.rs/neotales-ssh) | SSH-2 wire codec, key exchange, authentication and transport; 79 default / 77 minimal normal packages (0 duplicates); OpenSSH 10.6p2 P-384/PQ interop verified | `neotales-x509 ^0.1` |
| `neotales-ssh-e2e` | `e2e` | `0.1.0` (`publish = false`) | - | - | - | - |

### [rs-vaelx-audit](https://github.com/neotales/rs-vaelx-audit) (`vaelx-audit/`, branch `dev`, `30db599`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `vaelx-audit` | `audit` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/vaelx-audit) | [docs.rs](https://docs.rs/vaelx-audit) | Configurable multi-sink audit pipeline with OTEL correlation, hostname enrichment, hash-chaining, and jittered batch retry | `neotales-retry`, `vaelx-audit-core` |
| `vaelx-audit-core` | `audit-core` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/vaelx-audit-core) | [docs.rs](https://docs.rs/vaelx-audit-core) | Core audit record types, OpenTelemetry correlation, privacy redaction, and sink/query traits | - |
| `vaelx-audit-sink-dbapi` | `audit-sink-dbapi` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/vaelx-audit-sink-dbapi) | [docs.rs](https://docs.rs/vaelx-audit-sink-dbapi) | Database AuditSink and AuditQueryStore over neotales-dbapi (SQLite, PostgreSQL, MySQL, MariaDB, MSSQL, ClickHouse, libSQL) | `neotales-dbapi`, `neotales-dbapi-clickhouse`, `neotales-dbapi-libsql`, `neotales-dbapi-mariadb`, `neotales-dbapi-mssql`, `neotales-dbapi-mysql`, `neotales-dbapi-postgres`, `neotales-dbapi-sqlite`, `neotales-migration`, `neotales-migration-clickhouse`, `neotales-migration-libsql`, `neotales-migration-mariadb`, `neotales-migration-mssql`, `neotales-migration-mysql`, `neotales-migration-postgres`, `neotales-migration-sqlite`, `vaelx-audit-core` |

### [rs-vaelx-auth](https://github.com/neotales/rs-vaelx-auth) (`vaelx-auth/`, branch `dev`, `cdd192b`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `vaelx-auth` | `auth` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth) | [docs.rs](https://docs.rs/vaelx-auth) | Embeddable multi-tenant authentication workflows (Argon2id, BLAKE3 sessions, MFA, Passkeys, API keys, RBAC) | `vaelx-auth-core` |
| `vaelx-auth-core` | `auth-core` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-core) | [docs.rs](https://docs.rs/vaelx-auth-core) | I/O-independent multi-tenant authentication types and AuthStore traits | - |
| `vaelx-auth-oidc` | `auth-oidc` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-oidc) | [docs.rs](https://docs.rs/vaelx-auth-oidc) | OpenID Connect and OAuth 2.0 Identity Provider engine (ES384 P-384 / EdDSA JWKS, PKCE S256, refresh rotation, client_credentials) | `vaelx-auth-core`, `vaelx-auth-verify` |
| `vaelx-auth-store-mssql` | `auth-store-mssql` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-store-mssql) | [docs.rs](https://docs.rs/vaelx-auth-store-mssql) | Microsoft SQL Server AuthStore adapter over neotales-dbapi for vaelx-auth | `neotales-dbapi`, `neotales-dbapi-mssql`, `neotales-migration`, `neotales-migration-mssql`, `vaelx-auth-core` |
| `vaelx-auth-store-mysql` | `auth-store-mysql` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-store-mysql) | [docs.rs](https://docs.rs/vaelx-auth-store-mysql) | MySQL AuthStore adapter over neotales-dbapi for vaelx-auth | `neotales-dbapi`, `neotales-dbapi-mysql`, `neotales-migration`, `neotales-migration-mysql`, `vaelx-auth-core` |
| `vaelx-auth-store-postgres` | `auth-store-postgres` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-store-postgres) | [docs.rs](https://docs.rs/vaelx-auth-store-postgres) | PostgreSQL AuthStore adapter over neotales-dbapi for vaelx-auth | `neotales-dbapi`, `neotales-dbapi-postgres`, `neotales-migration`, `neotales-migration-postgres`, `vaelx-auth-core` |
| `vaelx-auth-store-sqlite` | `auth-store-sqlite` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-store-sqlite) | [docs.rs](https://docs.rs/vaelx-auth-store-sqlite) | SQLite AuthStore adapter over neotales-dbapi for vaelx-auth | `neotales-dbapi`, `neotales-dbapi-sqlite`, `neotales-migration`, `neotales-migration-sqlite`, `vaelx-auth-core` |
| `vaelx-auth-verify` | `auth-verify` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-auth-verify) | [docs.rs](https://docs.rs/vaelx-auth-verify) | Zero-database stateless ES384 (P-384) and EdDSA (Ed25519) JWT and JWKS verifier for OIDC tokens | - |
| `vaelx-axum-auth` | `axum-auth` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-axum-auth) | [docs.rs](https://docs.rs/vaelx-axum-auth) | Framework-agnostic Axum integration for vaelx-auth with zero laravel-rust dependency | `vaelx-auth`, `vaelx-auth-core` |
| `vaelx-auth-e2e-axum` | `e2e-axum` | `0.0.0-alpha.4` (`publish = false`) | - | - | Non-shipping Axum E2E test harness serving vaelx-axum-auth JSON, HTMX, and static UI examples | `neotales-dbapi`, `neotales-dbapi-sqlite`, `vaelx-auth`, `vaelx-auth-core`, `vaelx-auth-store-sqlite`, `vaelx-axum-auth` |
| `vaelx-auth-e2e-laravel` | `e2e-laravel` | `0.0.0-alpha.4` (`publish = false`) | - | - | Non-shipping Laravel Rust E2E test harness serving vaelx-laravel-auth JSON, HTMX, and static UI examples | `vaelx-auth`, `vaelx-auth-core`, `vaelx-laravel-auth`, `vaelx-laravel-dbapi` |
| `vaelx-laravel-auth` | `laravel-auth` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/vaelx-laravel-auth) | [docs.rs](https://docs.rs/vaelx-laravel-auth) | Embeddable multi-tenant Vael Auth integration for Laravel Rust over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mssql`, `neotales-dbapi-mysql`, `neotales-dbapi-postgres`, `neotales-migration`, `vaelx-auth`, `vaelx-auth-core`, `vaelx-auth-store-mssql`, `vaelx-auth-store-mysql`, `vaelx-auth-store-postgres`, `vaelx-auth-store-sqlite`, `vaelx-laravel-dbapi` |

### [rs-vaelx-laravel-config](https://github.com/neotales/rs-vaelx-laravel-config) (`vaelx-laravel-config/`, branch `dev`, `0e658eb`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `vaelx-laravel-config` | `.` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/vaelx-laravel-config) | [docs.rs](https://docs.rs/vaelx-laravel-config) | Layered neotales-config integration and hot reload for Laravel Rust | `neotales-config`, `neotales-config-keepass` |

### [rs-vaelx-laravel-dbapi](https://github.com/neotales/rs-vaelx-laravel-dbapi) (`vaelx-laravel-dbapi/`, branch `dev`, `0e6accc`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `vaelx-laravel-dbapi` | `.` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/vaelx-laravel-dbapi) | [docs.rs](https://docs.rs/vaelx-laravel-dbapi) | neotales-dbapi pools, migrations, models, and zero-sqlx session/cache/queue drivers for Laravel Rust | `neotales-dbapi`, `neotales-dbapi-d1`, `neotales-dbapi-libsql`, `neotales-dbapi-mariadb`, `neotales-dbapi-mssql`, `neotales-dbapi-mysql`, `neotales-dbapi-postgres`, `neotales-dbapi-sqlite`, `neotales-migration`, `neotales-migration-libsql`, `neotales-migration-mariadb`, `neotales-migration-mssql`, `neotales-migration-mysql`, `neotales-migration-postgres`, `neotales-migration-sqlite` |

### [rs-vaelx-laravel-resilience](https://github.com/neotales/rs-vaelx-laravel-resilience) (`vaelx-laravel-resilience/`, branch `dev`, `4dcdff8`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `vaelx-laravel-resilience` | `.` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/vaelx-laravel-resilience) | [docs.rs](https://docs.rs/vaelx-laravel-resilience) | Retry, backoff, circuit-breaker, bulkhead, HTTP resilience, and GCRA throttling for Laravel Rust | `neotales-resilience`, `neotales-resilience-http`, `neotales-retry` |

### [rs-vaults](https://github.com/neotales/rs-vaults) (`vaults/`, branch `dev`, `3cf023a`; released 2026-12-14, tag `v0.1.0`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-vaults` | `.` | `0.1.0` | [`0.1.0`](https://crates.io/crates/neotales-vaults) | [docs.rs](https://docs.rs/neotales-vaults) | Unified vault interfaces, registry, and opt-in secret, key, and certificate providers (pure-Rust E2EE HTTP Vaultwarden, synchronous REST v1 GCP, zero `tonic`/`prost`/`tokio` in normal graph) | `neotales-retry ^0.1`, `neotales-resilience ^0.1`, optional `neotales-age ^0.1`, `neotales-exec ^0.1`, `neotales-keepass ^0.1`, `neotales-x509 ^0.1` |

### [rs-x509](https://github.com/neotales/rs-x509) (`x509/`, branch `dev`, `c786b1f`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` / `vaelx-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-x509` | `.` | `0.1.0` | [`0.0.0-alpha.7`](https://crates.io/crates/neotales-x509) | [docs.rs](https://docs.rs/neotales-x509) | Classical and post-quantum ML-DSA (RFC 9881) X.509 PKI and CSRs, certificate inspection, PEM, and SSH conversions | - |
