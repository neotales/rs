# Repository and Crate Inventory

Generated from local repository checkouts by [`tools/audit-deps.py`](tools/audit-deps.py).

## Repositories

| Local Dir | GitHub Repo | Crates | Local Version | crates.io | `zeroize` (`Cargo.lock`) | Description |
| --- | --- | ---: | --- | --- | --- | --- |
| `age/` | [rs-age](https://github.com/neotales/rs-age) | 1 | `0.0.0-alpha.4` | `0.0.0-alpha.4` | `1.9.2` | age v1 file encryption: recipients, identities, plugins, and encrypted containers |
| `args/` | [rs-args](https://github.com/neotales/rs-args) | 1 | `0.0.0-alpha.1` | `0.0.0-alpha.1` | - | Split, join, parse, and build command-line arguments, with no shell evaluation |
| `config/` | [rs-config](https://github.com/neotales/rs-config) | 2 | `0.0.0-alpha.0` | unpublished | `1.9.2` | Multi-crate workspace containing `neotales-config`, `neotales-config-keepass`. |
| `db/` | [rs-db](https://github.com/neotales/rs-db) | 24 | `0.0.0`, `0.0.0-alpha.2` | `0.0.0-alpha.2` | `1.9.2` | Multi-crate workspace containing `neotales-dbapi`, `neotales-dbapi-clickhouse`, `neotales-dbapi-d1`, `d1-emulator-worker`, and 21 more. |
| `docker/` | [rs-docker](https://github.com/neotales/rs-docker) | 5 | `0.0.0-alpha.3` | `0.0.0-alpha.2` | `1.9.2` | Multi-crate workspace containing `neotales-docker-bake`, `neotales-docker-buildkit`, `neotales-docker-compose`, `neotales-docker`, and 1 more. |
| `dotenv/` | [rs-dotenv](https://github.com/neotales/rs-dotenv) | 1 | `0.0.0-alpha.1` | `0.0.0-alpha.1` | - | Parse, edit and write dotenv documents with no I/O, no interpolation and no key policy |
| `env/` | [rs-env](https://github.com/neotales/rs-env) | 1 | `0.0.0-alpha.1` | `0.0.0-alpha.1` | - | Environment interpolation, PATH composition, reversible shell diffs, and explicit process-environment access |
| `exec/` | [rs-exec](https://github.com/neotales/rs-exec) | 3 | `0.0.0-alpha.2` | `0.0.0-alpha.2` | - | Multi-crate workspace containing `neotales-exec`, `neotales-exec-script`, `neotales-run-script`. |
| `gotmpl/` | [rs-gotmpl](https://github.com/neotales/rs-gotmpl) | 2 | `0.0.0-alpha.0`, `0.0.0-alpha.1` | `0.0.0-alpha.1` | - | Multi-crate workspace containing `adapter`, `neotales-gotmpl`, `neotales-sprig`. |
| `keepass/` | [rs-keepass](https://github.com/neotales/rs-keepass) | 2 | `0.0.0-alpha.3` | `0.0.0-alpha.3` | `1.9.2` | Multi-crate workspace containing `neotales-keepass`, `neotales-keepass-platform`. |
| `ospm/` | [rs-ospm](https://github.com/neotales/rs-ospm) | 20 | `0.0.0`, `0.0.0-alpha.0` | unpublished | `1.9.2` | Multi-crate workspace containing `neotales-ospm-apt`, `neotales-ospm-apt-cli`, `neotales-ospm-apt-shim`, `neotales-ospm-aqua`, and 16 more. |
| `repo-template/` | [rs-repo-template](https://github.com/neotales/rs-repo-template) | 0 | template | n/a | n/a | CI, supply-chain policy, and workflow template copied into neotales Rust repositories. |
| `retry/` | [rs-retry](https://github.com/neotales/rs-retry) | 3 | `0.0.0-alpha.1` | `0.0.0-alpha.1` | - | Multi-crate workspace containing `neotales-resilience`, `neotales-resilience-http`, `neotales-retry`. |
| `ssh/` | [rs-ssh](https://github.com/neotales/rs-ssh) | 2 | `0.0.0-alpha.3` | `0.0.0-alpha.3` | `1.9.2` | Multi-crate workspace containing `neotales-ssh`, `neotales-ssh-e2e`. |
| `vaults/` | [rs-vaults](https://github.com/neotales/rs-vaults) | 15 | `0.0.0-alpha.0` | unpublished | `1.9.2` | Multi-crate workspace containing `neotales-vaults-age-json`, `neotales-vaults-age-sqlite`, `neotales-vaults-aws`, `neotales-vaults-azure`, and 11 more. |
| `x509/` | [rs-x509](https://github.com/neotales/rs-x509) | 1 | `0.0.0-alpha.4` | `0.0.0-alpha.4` | `1.9.2` | X.509 certificate identifiers, parsing and generation, and the SSH wire conversions for certificates and keys |

## Crates by Repository

### [rs-age](https://github.com/neotales/rs-age) (`age/`, branch `dev`, `8951a71`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-age` | `.` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/neotales-age) | [docs.rs](https://docs.rs/neotales-age) | age v1 file encryption: recipients, identities, plugins, and encrypted containers | `neotales-x509` |

### [rs-args](https://github.com/neotales/rs-args) (`args/`, branch `dev`, `c45afef`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-args` | `.` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-args) | [docs.rs](https://docs.rs/neotales-args) | Split, join, parse, and build command-line arguments, with no shell evaluation | - |

### [rs-config](https://github.com/neotales/rs-config) (`config/`, branch `dev`, `76f0347`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-config` | `config` | `0.0.0-alpha.0` | unpublished | - | Process-local configuration: ordered sources merged into one immutable, typed snapshot | `neotales-dotenv`, `neotales-env` |
| `neotales-config-keepass` | `keepass` | `0.0.0-alpha.0` | unpublished | - | Opt-in KeePass KDBX configuration source: explicit entry fields mapped to explicit paths | `neotales-config`, `neotales-keepass` |

### [rs-db](https://github.com/neotales/rs-db) (`db/`, branch `dev`, `e12c894`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-dbapi` | `dbapi` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi) | [docs.rs](https://docs.rs/neotales-dbapi) | Driver-neutral SQL execution with asynchronous and synchronous row access | `neotales-dbapi-macros`, `neotales-resilience` |
| `neotales-dbapi-clickhouse` | `dbapi-clickhouse` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-clickhouse) | [docs.rs](https://docs.rs/neotales-dbapi-clickhouse) | Native-protocol ClickHouse provider for neotales-dbapi | `neotales-dbapi`, `neotales-klickhouse` |
| `neotales-dbapi-d1` | `dbapi-d1` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-d1) | [docs.rs](https://docs.rs/neotales-dbapi-d1) | Experimental uncertain writes and requery paging over Cloudflare D1; DBAPI operations fail closed | `neotales-dbapi` |
| `d1-emulator-worker` | `dbapi-d1/emulator/worker` | `0.0.0` (`publish = false`) | - | - | - | `neotales-dbapi`, `neotales-dbapi-d1` |
| `neotales-dbapi-libsql` | `dbapi-libsql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-libsql) | [docs.rs](https://docs.rs/neotales-dbapi-libsql) | Remote libSQL/Turso provider for neotales-dbapi | `neotales-dbapi`, `neotales-libsql` |
| `neotales-dbapi-macros` | `dbapi-macros` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-macros) | [docs.rs](https://docs.rs/neotales-dbapi-macros) | Procedural macros (FromRow, Table, and sql!) for neotales-dbapi | - |
| `neotales-dbapi-mariadb` | `dbapi-mariadb` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-mariadb) | [docs.rs](https://docs.rs/neotales-dbapi-mariadb) | MariaDB provider for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mysql` |
| `neotales-dbapi-mssql` | `dbapi-mssql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-mssql) | [docs.rs](https://docs.rs/neotales-dbapi-mssql) | SQL Server provider for neotales-dbapi backed by pure-Rust tiberius | `neotales-dbapi` |
| `neotales-dbapi-mysql` | `dbapi-mysql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-mysql) | [docs.rs](https://docs.rs/neotales-dbapi-mysql) | MySQL provider for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-tls`, `neotales-mysql-wire` |
| `neotales-dbapi-postgres` | `dbapi-postgres` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-postgres) | [docs.rs](https://docs.rs/neotales-dbapi-postgres) | PostgreSQL provider for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-tls`, `neotales-tokio-postgres` |
| `neotales-dbapi-sqlite` | `dbapi-sqlite` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-sqlite) | [docs.rs](https://docs.rs/neotales-dbapi-sqlite) | SQLite provider for neotales-dbapi built directly on rusqlite | `neotales-dbapi` |
| `neotales-dbapi-tls` | `dbapi-tls` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-dbapi-tls) | [docs.rs](https://docs.rs/neotales-dbapi-tls) | Pure-Rust verified TLS transport and RFC 5929 channel binding for neotales-dbapi providers | `neotales-dbapi` |
| `neotales-klickhouse` | `klickhouse` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-klickhouse) | [docs.rs](https://docs.rs/neotales-klickhouse) | Fork of klickhouse 0.16.0 used as the native ClickHouse transport for neotales-dbapi-clickhouse | - |
| `neotales-libsql` | `libsql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-libsql) | [docs.rs](https://docs.rs/neotales-libsql) | Remote-only libSQL transport fork used by neotales-dbapi-libsql | - |
| `neotales-migration` | `migration` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration) | [docs.rs](https://docs.rs/neotales-migration) | Driver-free validated SQL migration planning and orchestration | - |
| `neotales-migration-clickhouse` | `migration-clickhouse` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-clickhouse) | [docs.rs](https://docs.rs/neotales-migration-clickhouse) | Explicit-recovery ClickHouse migrations over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-clickhouse`, `neotales-migration` |
| `neotales-migration-libsql` | `migration-libsql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-libsql) | [docs.rs](https://docs.rs/neotales-migration-libsql) | Transactional remote libSQL/Turso backend for neotales-migration | `neotales-dbapi`, `neotales-dbapi-libsql`, `neotales-migration` |
| `neotales-migration-mariadb` | `migration-mariadb` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-mariadb) | [docs.rs](https://docs.rs/neotales-migration-mariadb) | Explicit-recovery MariaDB migrations over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mariadb`, `neotales-migration` |
| `neotales-migration-mssql` | `migration-mssql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-mssql) | [docs.rs](https://docs.rs/neotales-migration-mssql) | Transactional SQL Server migrations over quiet dbapi and transaction-owned application locks | `neotales-dbapi`, `neotales-dbapi-mssql`, `neotales-migration` |
| `neotales-migration-mysql` | `migration-mysql` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-mysql) | [docs.rs](https://docs.rs/neotales-migration-mysql) | Explicit-recovery MySQL migrations over neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-mysql`, `neotales-migration` |
| `neotales-migration-postgres` | `migration-postgres` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-postgres) | [docs.rs](https://docs.rs/neotales-migration-postgres) | Locked transactional PostgreSQL migrations over quiet dbapi | `neotales-dbapi`, `neotales-migration` |
| `neotales-migration-sqlite` | `migration-sqlite` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-migration-sqlite) | [docs.rs](https://docs.rs/neotales-migration-sqlite) | Transactional SQLite backend for neotales-migration | `neotales-dbapi`, `neotales-dbapi-sqlite`, `neotales-migration` |
| `neotales-mysql-wire` | `mysql-wire` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-mysql-wire) | [docs.rs](https://docs.rs/neotales-mysql-wire) | Clean-room pure-Rust MySQL protocol v10 wire driver for neotales-dbapi | `neotales-dbapi`, `neotales-dbapi-tls` |
| `neotales-tokio-postgres` | `tokio-postgres` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-tokio-postgres) | [docs.rs](https://docs.rs/neotales-tokio-postgres) | A native, asynchronous PostgreSQL client | - |
| `neotales-tokio-postgres-conformance` | `tokio-postgres/conformance` | `0.0.0` | unpublished | - | Runs the unmodified upstream tokio-postgres 0.7.18 tests against the quiet fork. | - |

### [rs-docker](https://github.com/neotales/rs-docker) (`docker/`, branch `dev`, `9d9a829`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-docker-bake` | `bake` | `0.0.0-alpha.3` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-docker-bake) | [docs.rs](https://docs.rs/neotales-docker-bake) | Normalized Docker Bake document parsing and target planning | `neotales-dotenv`, `neotales-env`, `neotales-gotmpl`, `neotales-sprig` |
| `neotales-docker-buildkit` | `buildkit` | `0.0.0-alpha.3` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-docker-buildkit) | [docs.rs](https://docs.rs/neotales-docker-buildkit) | Explicit BuildKit builder and solve contracts with a fixture adapter | - |
| `neotales-docker-compose` | `compose` | `0.0.0-alpha.3` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-docker-compose) | [docs.rs](https://docs.rs/neotales-docker-compose) | Explicit, daemon-free Compose document and resolution primitives | `neotales-dotenv`, `neotales-env`, `neotales-gotmpl`, `neotales-sprig` |
| `neotales-docker` | `engine` | `0.0.0-alpha.3` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-docker) | [docs.rs](https://docs.rs/neotales-docker) | Repository-native Docker Engine API client | `neotales-docker-buildkit`, `neotales-ssh` |
| `neotales-oci-distribution` | `oci` | `0.0.0-alpha.3` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-oci-distribution) | [docs.rs](https://docs.rs/neotales-oci-distribution) | Transport-neutral OCI Distribution reference parsing, content digests, media-type negotiation and registry credential policy | - |

### [rs-dotenv](https://github.com/neotales/rs-dotenv) (`dotenv/`, branch `dev`, `6af1418`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-dotenv` | `.` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-dotenv) | [docs.rs](https://docs.rs/neotales-dotenv) | Parse, edit and write dotenv documents with no I/O, no interpolation and no key policy | - |

### [rs-env](https://github.com/neotales/rs-env) (`env/`, branch `dev`, `eae3952`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-env` | `.` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-env) | [docs.rs](https://docs.rs/neotales-env) | Environment interpolation, PATH composition, reversible shell diffs, and explicit process-environment access | - |

### [rs-exec](https://github.com/neotales/rs-exec) (`exec/`, branch `dev`, `4148cca`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-exec` | `exec` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-exec) | [docs.rs](https://docs.rs/neotales-exec) | Run external commands and pipelines with owned, chainable builders and no shell evaluation | `neotales-args` |
| `neotales-exec-script` | `exec-script` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-exec-script) | [docs.rs](https://docs.rs/neotales-exec-script) | Portable command script parser and runner (.vrun) with gotmpl, sprig, env, and dotenv support | `neotales-args`, `neotales-dotenv`, `neotales-env`, `neotales-exec`, `neotales-gotmpl`, `neotales-sprig` |
| `neotales-run-script` | `run-script` | `0.0.0-alpha.2` | [`0.0.0-alpha.2`](https://crates.io/crates/neotales-run-script) | [docs.rs](https://docs.rs/neotales-run-script) | Build neotales-exec commands for 28 shell and scripting runtimes including bash, sh, node, Python, Go, .NET, and PowerShell | `neotales-exec` |

### [rs-gotmpl](https://github.com/neotales/rs-gotmpl) (`gotmpl/`, branch `dev`, `b1244b8`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `adapter` | `adapter` | `0.0.0-alpha.0` (`publish = false`) | - | - | Not published: the value conversion that loads neotales-sprig into neotales-gotmpl | `neotales-gotmpl`, `neotales-sprig` |
| `neotales-gotmpl` | `gotmpl` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-gotmpl) | [docs.rs](https://docs.rs/neotales-gotmpl) | Pure, safe Go text/template parsing and rendering, with the function map supplied by the caller | - |
| `neotales-sprig` | `sprig` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-sprig) | [docs.rs](https://docs.rs/neotales-sprig) | Safe, deterministic Sprig-compatible template helper functions, with no clock, randomness or filesystem access | - |

### [rs-keepass](https://github.com/neotales/rs-keepass) (`keepass/`, branch `dev`, `b73d5cf`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-keepass` | `keepass` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-keepass) | [docs.rs](https://docs.rs/neotales-keepass) | Headless, bounded KeePass KDBX document and wire codec | - |
| `neotales-keepass-platform` | `keepass-platform` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-keepass-platform) | [docs.rs](https://docs.rs/neotales-keepass-platform) | Optional platform-specific memory protection adapters for neotales-keepass | `neotales-keepass` |

### [rs-ospm](https://github.com/neotales/rs-ospm) (`ospm/`, branch `dev`, `9ce4631`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-ospm-apt` | `apt` | `0.0.0-alpha.0` | unpublished | - | Rust client for the neotales APT C ABI | `neotales-ospm-core` |
| `neotales-ospm-apt-cli` | `apt-cli` | `0.0.0-alpha.0` | unpublished | - | APT command-line backend for operating system package management | `neotales-ospm-core` |
| `neotales-ospm-apt-shim` | `apt-shim` | `0.0.0-alpha.0` | unpublished | - | C ABI for selected libapt-pkg operations | - |
| `neotales-ospm-aqua` | `aqua` | `0.0.0-alpha.0` | unpublished | - | Strict Aqua registry release recipe support | `neotales-ospm-archive`, `neotales-ospm-github`, `neotales-ospm-release` |
| `neotales-ospm-archive` | `archive` | `0.0.0-alpha.0` | unpublished | - | Verified archive downloads and executable installation | - |
| `neotales-ospm-brew-cli` | `brew` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for Homebrew formulae and casks | - |
| `neotales-ospm-bun-cli` | `bun` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for Bun project and global packages | - |
| `neotales-ospm-cargo-cli` | `cargo-tool` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for Cargo executable installation | `neotales-ospm-core` |
| `neotales-ospm-core` | `core` | `0.0.0-alpha.0` | unpublished | - | Portable capability traits for operating system package managers | - |
| `neotales-ospm-deno-cli` | `deno` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for Deno global tools and project dependencies | - |
| `neotales-ospm-e2e` | `e2e` | `0.0.0` | unpublished | - | Containerised integration tests for the OSPM APT command-line backend | - |
| `neotales-ospm-github` | `github` | `0.0.0-alpha.0` | unpublished | - | GitHub release asset provider | `neotales-ospm-archive`, `neotales-ospm-release` |
| `neotales-ospm-gitlab` | `gitlab` | `0.0.0-alpha.0` | unpublished | - | GitLab release asset provider | `neotales-ospm-archive`, `neotales-ospm-release` |
| `neotales-ospm-go-cli` | `go-tool` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for installing Go commands | - |
| `neotales-ospm-npm-cli` | `npm` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for npm global packages | `neotales-ospm-core` |
| `neotales-ospm-pacman` | `pacman` | `0.0.0-alpha.0` | unpublished | - | MIT client for the libalpm C ABI shim | `neotales-ospm-core` |
| `neotales-ospm-pacman-cli` | `pacman-cli` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for pacman | `neotales-ospm-core` |
| `neotales-ospm-pacman-shim` | `pacman-shim` | `0.0.0-alpha.0` | unpublished | - | C ABI shim for native libalpm access | `neotales-ospm-core` |
| `neotales-ospm-pnpm-cli` | `pnpm` | `0.0.0-alpha.0` | unpublished | - | Explicit process backend for pnpm global tools and project dependencies | - |
| `neotales-ospm-release` | `release` | `0.0.0-alpha.0` | unpublished | - | Release asset selection for package manager providers | - |

### [rs-retry](https://github.com/neotales/rs-retry) (`retry/`, branch `dev`, `ee9fe57`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-resilience` | `resilience` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-resilience) | [docs.rs](https://docs.rs/neotales-resilience) | A policy pipeline for timeouts, retries, circuit breakers, and load shedding, with no runtime | `neotales-retry` |
| `neotales-resilience-http` | `resilience-http` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-resilience-http) | [docs.rs](https://docs.rs/neotales-resilience-http) | HTTP classification and replay checks for neotales-resilience | - |
| `neotales-retry` | `retry` | `0.0.0-alpha.1` | [`0.0.0-alpha.1`](https://crates.io/crates/neotales-retry) | [docs.rs](https://docs.rs/neotales-retry) | An immutable retry policy with fixed, exponential, and jittered backoff, and no runtime | - |

### [rs-ssh](https://github.com/neotales/rs-ssh) (`ssh/`, branch `dev`, `b1c73b3`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-ssh` | `.` | `0.0.0-alpha.3` | [`0.0.0-alpha.3`](https://crates.io/crates/neotales-ssh) | [docs.rs](https://docs.rs/neotales-ssh) | SSH-2 wire codec, key exchange, authentication and transport | `neotales-x509` |
| `neotales-ssh-e2e` | `e2e` | `0.0.0-alpha.3` | unpublished | - | - | - |

### [rs-vaults](https://github.com/neotales/rs-vaults) (`vaults/`, branch `dev`, `dd7c7ea`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-vaults-age-json` | `age-json` | `0.0.0-alpha.0` | unpublished | - | Age-encrypted JSON vault provider | `neotales-age`, `neotales-vaults-core` |
| `neotales-vaults-age-sqlite` | `age-sqlite` | `0.0.0-alpha.0` | unpublished | - | Age-encrypted SQLite vault provider | `neotales-age`, `neotales-vaults-core` |
| `neotales-vaults-aws` | `aws` | `0.0.0-alpha.0` | unpublished | - | AWS Secrets Manager provider for neotales-vaults | `neotales-vaults-core` |
| `neotales-vaults-azure` | `azure` | `0.0.0-alpha.0` | unpublished | - | Azure Key Vault secret provider for neotales-vaults | `neotales-vaults-core` |
| `neotales-vaults-core` | `core` | `0.0.0-alpha.0` | unpublished | - | Provider-neutral vault interfaces and references | `neotales-resilience`, `neotales-retry` |
| `neotales-vaults-crypto` | `crypto` | `0.0.0-alpha.0` | unpublished | - | Key and certificate utilities for neotales-vaults | `neotales-vaults-core`, `neotales-x509` |
| `neotales-vaults-gcp` | `gcp` | `0.0.0-alpha.0` | unpublished | - | Google Cloud Secret Manager provider for neotales-vaults | `neotales-vaults-core` |
| `neotales-vaults-infisical` | `infisical` | `0.0.0-alpha.0` | unpublished | - | Infisical secret provider for neotales-vaults | `neotales-vaults-core` |
| `neotales-vaults-keepass` | `keepass` | `0.0.0-alpha.0` | unpublished | - | KeePass KDBX provider for neotales-vaults | `neotales-keepass`, `neotales-vaults-core` |
| `neotales-vaults-local-crypto` | `local-crypto` | `0.0.0-alpha.0` | unpublished | - | Local value encryption with versioned vault-backed keys | `neotales-vaults-core` |
| `neotales-vaults-local-json` | `local-json` | `0.0.0-alpha.0` | unpublished | - | Versioned JSON vault using a vault-backed encryption key | `neotales-vaults-core`, `neotales-vaults-local-crypto` |
| `neotales-vaults-os` | `os` | `0.0.0-alpha.0` | unpublished | - | OS credential store provider for neotales-vaults | `neotales-vaults-core` |
| `neotales-vaults-vault` | `vault` | `0.0.0-alpha.0` | unpublished | - | Vault KV v2 provider for neotales-vaults | `neotales-vaults-core` |
| `neotales-vaults` | `vaults` | `0.0.0-alpha.0` | unpublished | - | Registry and URI resolution for vault drivers | `neotales-vaults-core` |
| `neotales-vaults-vaultwarden` | `vaultwarden` | `0.0.0-alpha.0` | unpublished | - | Vaultwarden provider using the Bitwarden CLI | `neotales-vaults-core` |

### [rs-x509](https://github.com/neotales/rs-x509) (`x509/`, branch `dev`, `9a12d89`)

| Crate | Path | Local Version | crates.io | docs.rs | Description | Internal `neotales-*` Deps |
| --- | --- | --- | --- | --- | --- | --- |
| `neotales-x509` | `.` | `0.0.0-alpha.4` | [`0.0.0-alpha.4`](https://crates.io/crates/neotales-x509) | [docs.rs](https://docs.rs/neotales-x509) | X.509 certificate identifiers, parsing and generation, and the SSH wire conversions for certificates and keys | - |
