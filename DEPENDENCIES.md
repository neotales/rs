# Shared Dependencies and Audit Status

Generated from workspace manifests and `Cargo.lock` files by [`tools/audit-deps.vts`](tools/audit-deps.vts).

## `zeroize` Status (latest on crates.io: `1.9.2`)

| Repository | Declared Requirement | `Cargo.lock` Version |
| --- | --- | --- |
| `age` | `1.9.2` | `1.9.2` |
| `config` | (transitive) | `1.9.2` |
| `db` | `1.9.2` | `1.9.2` |
| `docker` | `1.9.2` | `1.9.2` |
| `keepass` | `1.9.2` | `1.9.2` |
| `laravel` | `1.9.2` | `1.9.2` |
| `notification-sinks` | `1.9.2` | `1.9.2` |
| `ospm` | (transitive) | `1.9.2` |
| `ssh` | `1.9.2` | `1.9.2` |
| `vaelx-audit` | (transitive) | `1.9.2` |
| `vaelx-auth` | `1.9.2` | `1.9.2` |
| `vaelx-laravel-config` | (transitive) | `1.9.2` |
| `vaelx-laravel-dbapi` | (transitive) | `1.9.2` |
| `vaelx-laravel-resilience` | (transitive) | `1.9.2` |
| `vaults` | `1.9.2` | `1.9.2` |
| `x509` | `1.9.2` | `1.9.2` |

## Internal `neotales-*` / `vaelx-*` Dependency Versions

| Dependency Crate | Latest Published | Consumers and Declared Requirements |
| --- | --- | --- |
| `neotales-age` | `0.0.0-alpha.7` | `vaults`: 0.0.0-alpha.7 |
| `neotales-args` | `0.0.0-alpha.1` | `exec`: 0.0.0-alpha.1 |
| `neotales-config` | `0.0.0-alpha.3` | `config`: 0.0.0-alpha.3; `laravel`: 0.0.0-alpha.0, path:vendor/rs-config/config; `vaelx-laravel-config`: 0.0.0-alpha.3 |
| `neotales-config-keepass` | `0.0.0-alpha.3` | `laravel`: path:vendor/rs-config/keepass; `vaelx-laravel-config`: 0.0.0-alpha.3 |
| `neotales-dbapi` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5, path:../../../dbapi; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-clickhouse` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `vaelx-audit`: 0.0.0-alpha.5 |
| `neotales-dbapi-d1` | `0.0.0-alpha.5` | `db`: path:../..; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-libsql` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-macros` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5 |
| `neotales-dbapi-mariadb` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-mssql` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-mysql` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-postgres` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-sqlite` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-dbapi-tls` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5 |
| `neotales-docker-buildkit` | `0.0.0-alpha.4` | `docker`: =0.0.0-alpha.4 |
| `neotales-dotenv` | `0.0.0-alpha.1` | `config`: 0.0.0-alpha.1; `docker`: 0.0.0-alpha.1; `exec`: 0.0.0-alpha.1; `laravel`: 0.0.0-alpha.1 |
| `neotales-env` | `0.0.0-alpha.2` | `config`: 0.0.0-alpha.2; `docker`: 0.0.0-alpha.2; `exec`: 0.0.0-alpha.1; `laravel`: 0.0.0-alpha.1 |
| `neotales-exec` | `0.0.0-alpha.6` | `exec`: 0.0.0-alpha.3; `ospm`: 0.0.0-alpha.3; `vaults`: 0.0.0-alpha.6 |
| `neotales-gotmpl` | `0.0.0-alpha.2` | `docker`: 0.0.0-alpha.2; `exec`: 0.0.0-alpha.1; `gotmpl`: path:../gotmpl; `laravel`: 0.0.0-alpha.1 |
| `neotales-keepass` | `0.0.0-alpha.6` | `config`: 0.0.0-alpha.6; `keepass`: =0.0.0-alpha.6; `laravel`: 0.0.0-alpha.3; `vaults`: 0.0.0-alpha.6 |
| `neotales-klickhouse` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5 |
| `neotales-laravel-auth-core` | `unpublished` | `laravel`: 0.0.0-alpha.0 |
| `neotales-laravel-auth-engine` | `unpublished` | `laravel`: 0.0.0-alpha.0, path:../auth-engine |
| `neotales-laravel-auth-store-mssql` | `unpublished` | `laravel`: 0.0.0-alpha.0 |
| `neotales-laravel-auth-store-mysql` | `unpublished` | `laravel`: 0.0.0-alpha.0 |
| `neotales-laravel-auth-store-postgres` | `unpublished` | `laravel`: 0.0.0-alpha.0 |
| `neotales-laravel-auth-store-sqlite` | `unpublished` | `laravel`: 0.0.0-alpha.0 |
| `neotales-laravel-dbapi` | `unpublished` | `laravel`: 0.0.0-alpha.0 |
| `neotales-libsql` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5 |
| `neotales-migration` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5; `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-migration-clickhouse` | `0.0.0-alpha.5` | `vaelx-audit`: 0.0.0-alpha.5 |
| `neotales-migration-libsql` | `0.0.0-alpha.5` | `vaelx-audit`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-migration-mariadb` | `0.0.0-alpha.5` | `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-migration-mssql` | `0.0.0-alpha.5` | `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-migration-mysql` | `0.0.0-alpha.5` | `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-migration-postgres` | `0.0.0-alpha.5` | `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-migration-sqlite` | `0.0.0-alpha.5` | `laravel`: 0.0.0-alpha.2; `vaelx-audit`: 0.0.0-alpha.5; `vaelx-auth`: 0.0.0-alpha.5; `vaelx-laravel-dbapi`: 0.0.0-alpha.5 |
| `neotales-mysql-wire` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5 |
| `neotales-ospm-archives` | `0.0.0-alpha.2` | `ospm`: 0.0.0-alpha.1 |
| `neotales-ospm-core` | `0.0.0-alpha.2` | `ospm`: 0.0.0-alpha.1 |
| `neotales-ospm-lang-tools` | `0.0.0-alpha.2` | `ospm`: 0.0.0-alpha.1 |
| `neotales-ospm-linux` | `0.0.0-alpha.2` | `ospm`: 0.0.0-alpha.1 |
| `neotales-ospm-unix` | `0.0.0-alpha.2` | `ospm`: 0.0.0-alpha.1 |
| `neotales-ospm-windows` | `0.0.0-alpha.2` | `ospm`: 0.0.0-alpha.1 |
| `neotales-resilience` | `0.0.0-alpha.2` | `db`: 0.0.0-alpha.2; `laravel`: 0.0.0-alpha.1; `vaelx-laravel-resilience`: 0.0.0-alpha.2; `vaults`: 0.0.0-alpha.2 |
| `neotales-resilience-http` | `0.0.0-alpha.2` | `notification-sinks`: 0.0.0-alpha.2; `vaelx-laravel-resilience`: 0.0.0-alpha.2 |
| `neotales-retry` | `0.0.0-alpha.2` | `db`: 0.0.0-alpha.2; `laravel`: 0.0.0-alpha.1; `notification-sinks`: 0.0.0-alpha.2; `retry`: =0.0.0-alpha.1; `vaelx-audit`: 0.0.0-alpha.2; `vaelx-laravel-resilience`: 0.0.0-alpha.2; `vaults`: 0.0.0-alpha.2 |
| `neotales-sprig` | `0.0.0-alpha.2` | `docker`: 0.0.0-alpha.2; `exec`: 0.0.0-alpha.1; `gotmpl`: path:../sprig; `laravel`: 0.0.0-alpha.1 |
| `neotales-ssh` | `0.0.0-alpha.6` | `docker`: 0.0.0-alpha.6; `ssh`: path:.. |
| `neotales-tokio-postgres` | `0.0.0-alpha.5` | `db`: =0.0.0-alpha.5, path:.. |
| `neotales-x509` | `0.0.0-alpha.7` | `age`: 0.0.0-alpha.7; `ssh`: 0.0.0-alpha.7; `vaults`: 0.0.0-alpha.7 |
| `vaelx-audit` | `0.0.0-alpha.3` | `vaelx-audit`: 0.0.0-alpha.3 |
| `vaelx-audit-core` | `0.0.0-alpha.3` | `vaelx-audit`: 0.0.0-alpha.3 |
| `vaelx-auth` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-auth-core` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-auth-store-mssql` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4, path:. |
| `vaelx-auth-store-mysql` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4, path:. |
| `vaelx-auth-store-postgres` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-auth-store-sqlite` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-auth-verify` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-axum-auth` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-laravel-auth` | `0.0.0-alpha.4` | `vaelx-auth`: 0.0.0-alpha.4 |
| `vaelx-laravel-dbapi` | `0.0.0-alpha.3` | `vaelx-auth`: 0.0.0-alpha.3; `vaelx-laravel-resilience`: 0.0.0-alpha.3 |

## Shared External Dependencies (2 or more repos)

| Crate | Latest Stable | Declared Across Repos | `Cargo.lock` Versions Across Repos |
| --- | --- | --- | --- |
| `aes` | `0.9.4` | `age`: 0.9.4; `keepass`: 0.9.4; `ssh`: 0.9.4; `vaults`: 0.9.4; `x509`: 0.9.4 | `age`: 0.9.4; `config`: 0.9.4; `docker`: 0.9.4; `keepass`: 0.9.4; `laravel`: 0.9.4; `ssh`: 0.9.4; `vaelx-auth`: 0.9.4; `vaelx-laravel-config`: 0.9.4; `vaelx-laravel-dbapi`: 0.9.4; `vaelx-laravel-resilience`: 0.9.4; `vaults`: 0.8.4, 0.9.4; `x509`: 0.9.4 |
| `aes-gcm` | `0.11.1` | `laravel`: 0.11.1; `ssh`: 0.11.1; `vaelx-auth`: 0.11.1; `vaults`: 0.11 | `docker`: 0.11.1; `laravel`: 0.11.1; `ssh`: 0.11.1; `vaelx-auth`: 0.11.1; `vaelx-laravel-config`: 0.11.1; `vaelx-laravel-dbapi`: 0.11.1; `vaelx-laravel-resilience`: 0.11.1; `vaults`: 0.11.1 |
| `argon2` | `0.6.0` | `keepass`: 0.6.0; `laravel`: 0.6; `vaelx-auth`: 0.6 | `config`: 0.6.0; `keepass`: 0.6.0; `laravel`: 0.6.0; `vaelx-auth`: 0.6.0; `vaelx-laravel-config`: 0.6.0; `vaults`: 0.6.0 |
| `async-trait` | `0.1.92` | `db`: 0.1; `laravel`: 0.1; `notification-sinks`: 0.1; `vaelx-audit`: 0.1; `vaelx-auth`: 0.1 | `db`: 0.1.92; `laravel`: 0.1.92; `notification-sinks`: 0.1.92; `ospm`: 0.1.92; `ssh`: 0.1.92; `vaelx-audit`: 0.1.92; `vaelx-auth`: 0.1.92; `vaelx-laravel-dbapi`: 0.1.92; `vaults`: 0.1.92 |
| `axum` | `0.8.9` | `notification-sinks`: 0.8; `vaelx-auth`: 0.8 | `db`: 0.8.9; `laravel`: 0.8.9; `notification-sinks`: 0.8.9; `ospm`: 0.8.9; `ssh`: 0.8.9; `vaelx-auth`: 0.8.9; `vaelx-laravel-config`: 0.8.9; `vaelx-laravel-dbapi`: 0.8.9; `vaelx-laravel-resilience`: 0.8.9; `vaults`: 0.8.9 |
| `base64` | `0.23.1` | `age`: 0.23; `db`: 0.23; `docker`: 0.23; `keepass`: 0.23; `laravel`: 0.22; `notification-sinks`: 0.22; `ssh`: 0.23; `vaelx-auth`: 0.22; `vaelx-laravel-config`: 0.22; `vaelx-laravel-dbapi`: 0.22; `vaelx-laravel-resilience`: 0.22; `vaults`: 0.23; `x509`: 0.23 | `age`: 0.23.1; `config`: 0.23.1; `db`: 0.21.7, 0.22.1, 0.23.1; `docker`: 0.23.1; `keepass`: 0.23.1; `laravel`: 0.21.7, 0.22.1, 0.23.1; `notification-sinks`: 0.22.1, 0.23.1; `ospm`: 0.22.1, 0.23.1; `ssh`: 0.22.1, 0.23.1; `vaelx-audit`: 0.21.7, 0.23.1; `vaelx-auth`: 0.21.7, 0.22.1, 0.23.1; `vaelx-laravel-config`: 0.22.1, 0.23.1; `vaelx-laravel-dbapi`: 0.21.7, 0.22.1, 0.23.1; `vaelx-laravel-resilience`: 0.22.1, 0.23.1; `vaults`: 0.22.1, 0.23.1; `x509`: 0.23.1 |
| `bcrypt` | `0.19.3` | `laravel`: 0.19.3; `vaelx-auth`: 0.19.3 | `laravel`: 0.19.3; `vaelx-auth`: 0.19.3; `vaelx-laravel-config`: 0.19.3; `vaelx-laravel-dbapi`: 0.19.3; `vaelx-laravel-resilience`: 0.19.3 |
| `blake3` | `1.8.9` | `laravel`: 1; `vaelx-auth`: 1 | `laravel`: 1.8.9; `vaelx-auth`: 1.8.9 |
| `bytes` | `1.12.2` | `db`: 1, 1.11; `docker`: 1 | `db`: 1.12.2; `docker`: 1.12.2; `laravel`: 1.12.2; `notification-sinks`: 1.12.2; `ospm`: 1.12.2; `retry`: 1.12.2; `ssh`: 1.12.2; `vaelx-audit`: 1.12.2; `vaelx-auth`: 1.12.2; `vaelx-laravel-config`: 1.12.2; `vaelx-laravel-dbapi`: 1.12.2; `vaelx-laravel-resilience`: 1.12.2; `vaults`: 1.12.2 |
| `cbc` | `0.2.1` | `age`: 0.2.1; `keepass`: 0.2.1; `vaults`: 0.2.1 | `age`: 0.2.1; `config`: 0.2.1; `keepass`: 0.2.1; `laravel`: 0.2.1; `vaelx-auth`: 0.2.1; `vaelx-laravel-config`: 0.2.1; `vaelx-laravel-dbapi`: 0.2.1; `vaelx-laravel-resilience`: 0.2.1; `vaults`: 0.1.2, 0.2.1 |
| `chacha20` | `0.10.2` | `keepass`: 0.10.2; `ssh`: 0.10.2 | `age`: 0.10.2; `config`: 0.10.2; `db`: 0.10.2; `docker`: 0.10.2; `keepass`: 0.10.2; `laravel`: 0.10.2; `notification-sinks`: 0.10.2; `ospm`: 0.10.2; `ssh`: 0.10.2; `vaelx-audit`: 0.10.2; `vaelx-auth`: 0.10.2; `vaelx-laravel-config`: 0.10.2; `vaelx-laravel-dbapi`: 0.10.2; `vaelx-laravel-resilience`: 0.10.2; `vaults`: 0.10.2 |
| `criterion` | `0.8.2` | `config`: 0.8; `laravel`: 0.8 | `config`: 0.8.2 |
| `ctr` | `0.10.1` | `age`: 0.10.1; `ssh`: 0.10.1; `x509`: 0.10.1 | `age`: 0.10.1; `docker`: 0.10.1; `laravel`: 0.10.1; `ssh`: 0.10.1; `vaelx-auth`: 0.10.1; `vaelx-laravel-config`: 0.10.1; `vaelx-laravel-dbapi`: 0.10.1; `vaelx-laravel-resilience`: 0.10.1; `vaults`: 0.10.1; `x509`: 0.10.1 |
| `des` | `0.9.0` | `age`: 0.9.0; `ssh`: 0.9.0 | `age`: 0.9.0; `docker`: 0.9.0; `ssh`: 0.9.0; `vaults`: 0.9.0 |
| `ed25519-dalek` | `3.0.0` | `age`: 3.0.0; `ssh`: 3.0.0; `vaelx-auth`: 3.0; `x509`: 3.0.0 | `age`: 3.0.0; `docker`: 3.0.0; `ssh`: 3.0.0; `vaelx-auth`: 3.0.0; `vaults`: 3.0.0; `x509`: 3.0.0 |
| `flate2` | `1.1.11` | `keepass`: 1.1; `ospm`: 1; `ssh`: 1.1 | `config`: 1.1.11; `docker`: 1.1.11; `keepass`: 1.1.11; `laravel`: 1.1.11; `ospm`: 1.1.11; `ssh`: 1.1.11; `vaelx-laravel-config`: 1.1.11; `vaults`: 1.1.11 |
| `futures-core` | `0.3.34` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.34; `docker`: 0.3.34; `laravel`: 0.3.34; `notification-sinks`: 0.3.34; `ospm`: 0.3.34; `ssh`: 0.3.34; `vaelx-audit`: 0.3.34; `vaelx-auth`: 0.3.34; `vaelx-laravel-config`: 0.3.34; `vaelx-laravel-dbapi`: 0.3.34; `vaelx-laravel-resilience`: 0.3.34; `vaults`: 0.3.34 |
| `futures-util` | `0.3.34` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.34; `docker`: 0.3.34; `laravel`: 0.3.34; `notification-sinks`: 0.3.34; `ospm`: 0.3.34; `ssh`: 0.3.34; `vaelx-audit`: 0.3.34; `vaelx-auth`: 0.3.34; `vaelx-laravel-config`: 0.3.34; `vaelx-laravel-dbapi`: 0.3.34; `vaelx-laravel-resilience`: 0.3.34; `vaults`: 0.3.34 |
| `getrandom` | `0.4.4` | `age`: 0.4; `db`: 0.4; `docker`: 0.4; `exec`: 0.4; `keepass`: 0.4; `laravel`: 0.4; `notification-sinks`: 0.4; `ssh`: 0.4; `vaelx-auth`: 0.3, 0.4; `vaelx-laravel-resilience`: 0.4; `vaults`: 0.4; `x509`: 0.4 | `age`: 0.2.17, 0.4.4; `config`: 0.4.4; `db`: 0.2.17, 0.3.4, 0.4.4; `docker`: 0.2.17, 0.4.4; `exec`: 0.4.3; `keepass`: 0.4.3; `laravel`: 0.2.17, 0.3.4, 0.4.3; `notification-sinks`: 0.2.17, 0.4.4; `ospm`: 0.2.17, 0.3.4, 0.4.4; `ssh`: 0.2.17, 0.4.4; `vaelx-audit`: 0.2.17, 0.4.4; `vaelx-auth`: 0.2.17, 0.3.4, 0.4.4; `vaelx-laravel-config`: 0.2.17, 0.3.4, 0.4.4; `vaelx-laravel-dbapi`: 0.2.17, 0.3.4, 0.4.4; `vaelx-laravel-resilience`: 0.2.17, 0.3.4, 0.4.4; `vaults`: 0.2.17, 0.4.4; `x509`: 0.2.17, 0.4.4 |
| `hex` | `0.4.3` | `notification-sinks`: 0.4; `vaelx-audit`: 0.4 | `db`: 0.4.3; `docker`: 0.4.3; `laravel`: 0.4.3; `notification-sinks`: 0.4.3; `ospm`: 0.4.3; `ssh`: 0.4.3; `vaelx-audit`: 0.4.3; `vaelx-auth`: 0.4.3; `vaelx-laravel-config`: 0.4.3; `vaelx-laravel-dbapi`: 0.4.3; `vaelx-laravel-resilience`: 0.4.3; `vaults`: 0.4.3 |
| `hmac` | `0.13.0` | `age`: 0.13.0; `keepass`: 0.13.0; `laravel`: 0.12; `notification-sinks`: 0.12; `ssh`: 0.13.0; `vaelx-auth`: 0.12; `vaults`: 0.13.0 | `age`: 0.13.0; `config`: 0.13.0; `db`: 0.13.0; `docker`: 0.13.0; `keepass`: 0.13.0; `laravel`: 0.12.1, 0.13.0; `notification-sinks`: 0.12.1; `ssh`: 0.13.0; `vaelx-audit`: 0.13.0; `vaelx-auth`: 0.12.1, 0.13.0; `vaelx-laravel-config`: 0.13.0; `vaelx-laravel-dbapi`: 0.13.0; `vaelx-laravel-resilience`: 0.13.0; `vaults`: 0.12.1, 0.13.0; `x509`: 0.13.0 |
| `http` | `1.6.0` | `db`: 1; `docker`: 1; `notification-sinks`: 1; `retry`: 1; `vaelx-auth`: 1; `vaelx-laravel-resilience`: 1 | `db`: 1.6.0; `docker`: 1.6.0; `laravel`: 1.6.0; `notification-sinks`: 1.6.0; `ospm`: 1.6.0; `retry`: 1.6.0; `ssh`: 1.6.0; `vaelx-audit`: 1.6.0; `vaelx-auth`: 1.6.0; `vaelx-laravel-config`: 1.6.0; `vaelx-laravel-dbapi`: 1.6.0; `vaelx-laravel-resilience`: 1.6.0; `vaults`: 1.6.0 |
| `http-body-util` | `0.1.5` | `db`: 0.1; `docker`: 0.1; `vaelx-auth`: 0.1 | `db`: 0.1.5; `docker`: 0.1.5; `laravel`: 0.1.5; `notification-sinks`: 0.1.5; `ospm`: 0.1.5; `ssh`: 0.1.5; `vaelx-audit`: 0.1.5; `vaelx-auth`: 0.1.5; `vaelx-laravel-config`: 0.1.5; `vaelx-laravel-dbapi`: 0.1.5; `vaelx-laravel-resilience`: 0.1.5; `vaults`: 0.1.5 |
| `hyper` | `1.13.1` | `db`: 1; `docker`: 1.3 | `db`: 1.13.1; `docker`: 1.13.1; `laravel`: 1.13.0; `notification-sinks`: 1.13.1; `ospm`: 1.13.1; `ssh`: 1.13.1; `vaelx-audit`: 1.13.1; `vaelx-auth`: 1.13.1; `vaelx-laravel-config`: 1.13.1; `vaelx-laravel-dbapi`: 1.13.1; `vaelx-laravel-resilience`: 1.13.1; `vaults`: 1.13.1 |
| `hyper-util` | `0.1.22` | `db`: 0.1; `docker`: 0.1.5 | `db`: 0.1.22; `docker`: 0.1.22; `laravel`: 0.1.21; `notification-sinks`: 0.1.22; `ospm`: 0.1.21; `ssh`: 0.1.22; `vaelx-audit`: 0.1.22; `vaelx-auth`: 0.1.22; `vaelx-laravel-config`: 0.1.22; `vaelx-laravel-dbapi`: 0.1.22; `vaelx-laravel-resilience`: 0.1.22; `vaults`: 0.1.22 |
| `indexmap` | `2.14.2` | `args`: 2; `db`: 2.13; `docker`: 2.12; `dotenv`: 2.12; `env`: 2.12 | `args`: 2.14.2; `config`: 2.14.2; `db`: 1.9.3, 2.14.2; `docker`: 2.14.2; `dotenv`: 2.14.2; `env`: 2.14.2; `exec`: 2.14.2; `laravel`: 1.9.3, 2.14.2; `ospm`: 1.9.3, 2.14.2; `ssh`: 1.9.3, 2.14.2; `vaelx-audit`: 2.14.2; `vaelx-auth`: 1.9.3, 2.14.2; `vaelx-laravel-config`: 2.14.2; `vaelx-laravel-dbapi`: 2.14.2; `vaelx-laravel-resilience`: 2.14.2; `vaults`: 1.9.3, 2.14.2 |
| `json5` | `1.3.8` | `config`: 1.3; `laravel`: 1.3 | `config`: 1.3.8; `laravel`: 1.3.8; `vaelx-laravel-config`: 1.3.8 |
| `jsonc-parser` | `0.34.2` | `config`: 0.34; `laravel`: 0.34 | `config`: 0.34.2; `laravel`: 0.34.2; `vaelx-laravel-config`: 0.34.2 |
| `laravel-rust` | `0.3.0` | `laravel`: 0.2.0; `vaelx-auth`: =0.2.0; `vaelx-laravel-config`: =0.2.0; `vaelx-laravel-dbapi`: =0.2.0; `vaelx-laravel-resilience`: =0.2.0 | `laravel`: 0.2.0; `vaelx-auth`: 0.2.0; `vaelx-laravel-config`: 0.2.0; `vaelx-laravel-dbapi`: 0.2.0; `vaelx-laravel-resilience`: 0.2.0 |
| `log` | `0.4.35` | `db`: 0.4; `docker`: 0.4 | `db`: 0.4.35; `docker`: 0.4.35; `keepass`: 0.4.35; `laravel`: 0.4.35; `notification-sinks`: 0.4.35; `ospm`: 0.4.35; `ssh`: 0.4.35; `vaelx-audit`: 0.4.35; `vaelx-auth`: 0.4.35; `vaelx-laravel-config`: 0.4.35; `vaelx-laravel-dbapi`: 0.4.35; `vaelx-laravel-resilience`: 0.4.35; `vaults`: 0.4.35 |
| `ml-dsa` | `0.1.3` | `ssh`: =0.1.2; `x509`: =0.1.2 | `age`: 0.1.2; `docker`: 0.1.2; `ssh`: 0.1.2; `vaults`: 0.1.2; `x509`: 0.1.2 |
| `p256` | `0.14.0` | `age`: 0.14.0; `ssh`: 0.14.0; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaelx-auth`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `p384` | `0.14.0` | `ssh`: 0.14.0; `vaelx-auth`: 0.14; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaelx-auth`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `p521` | `0.14.1` | `ssh`: 0.14.1; `x509`: 0.14.1 | `age`: 0.14.1; `docker`: 0.14.1; `ssh`: 0.14.1; `vaelx-auth`: 0.14.1; `vaults`: 0.14.1; `x509`: 0.14.1 |
| `percent-encoding` | `2.3.2` | `db`: 2.0; `vaults`: 2 | `db`: 2.3.2; `docker`: 2.3.2; `laravel`: 2.3.2; `notification-sinks`: 2.3.2; `ospm`: 2.3.2; `ssh`: 2.3.2; `vaelx-audit`: 2.3.2; `vaelx-auth`: 2.3.2; `vaelx-laravel-config`: 2.3.2; `vaelx-laravel-dbapi`: 2.3.2; `vaelx-laravel-resilience`: 2.3.2; `vaults`: 2.3.2 |
| `rcgen` | `0.14.12` | `db`: 0.14.10; `docker`: 0.14.10; `vaults`: 0.14.12; `x509`: 0.14.12 | `age`: 0.14.12; `db`: 0.14.12; `docker`: 0.14.12; `ssh`: 0.14.12; `vaults`: 0.14.12; `x509`: 0.14.12 |
| `regex` | `1.13.2` | `args`: 1; `docker`: 1; `ospm`: 1 | `args`: 1.13.2; `config`: 1.13.2; `db`: 1.13.2; `docker`: 1.13.2; `exec`: 1.13.2; `laravel`: 1.13.2; `ospm`: 1.12.4; `ssh`: 1.13.2; `vaelx-audit`: 1.13.2; `vaelx-auth`: 1.13.2; `vaelx-laravel-config`: 1.13.2; `vaelx-laravel-dbapi`: 1.13.2; `vaelx-laravel-resilience`: 1.13.2; `vaults`: 1.13.2 |
| `reqwest` | `0.13.5` | `notification-sinks`: 0.12; `ospm`: 0.12; `vaelx-auth`: 0.12; `vaelx-laravel-resilience`: 0.12 | `laravel`: 0.13.5; `notification-sinks`: 0.12.28; `ospm`: 0.12.28; `vaelx-auth`: 0.12.28, 0.13.5; `vaelx-laravel-config`: 0.13.5; `vaelx-laravel-dbapi`: 0.13.5; `vaelx-laravel-resilience`: 0.12.28, 0.13.5 |
| `rsa` | `0.10.0` | `age`: 0.10.0; `docker`: 0.10.0; `ssh`: 0.10.0; `vaults`: 0.10; `x509`: 0.10.0 | `age`: 0.10.0; `docker`: 0.10.0; `ssh`: 0.10.0; `vaelx-auth`: 0.10.0; `vaults`: 0.10.0; `x509`: 0.10.0 |
| `rusqlite` | `0.44.0` | `db`: 0.43; `vaults`: 0.43 | `db`: 0.43.0; `laravel`: 0.43.0; `vaelx-audit`: 0.43.0; `vaelx-auth`: 0.43.0; `vaelx-laravel-dbapi`: 0.43.0; `vaelx-laravel-resilience`: 0.43.0; `vaults`: 0.43.0 |
| `rustix` | `1.1.6` | `db`: 1.1; `docker`: 1.1.6; `exec`: 1.1.6; `ssh`: 1.1.6 | `config`: 1.1.6; `db`: 1.1.6; `docker`: 1.1.6; `exec`: 1.1.6; `keepass`: 1.1.6; `laravel`: 1.1.6; `ospm`: 1.1.6; `ssh`: 1.1.6; `vaelx-audit`: 1.1.6; `vaelx-auth`: 1.1.6; `vaelx-laravel-config`: 1.1.6; `vaelx-laravel-dbapi`: 1.1.6; `vaelx-laravel-resilience`: 1.1.6; `vaults`: 1.1.6 |
| `rustls` | `0.23.48` | `db`: 0.23, 0.23.48; `docker`: 0.23 | `db`: 0.23.48; `docker`: 0.23.48; `laravel`: 0.23.48; `notification-sinks`: 0.23.48; `ospm`: 0.23.48; `ssh`: 0.23.48; `vaelx-audit`: 0.23.48; `vaelx-auth`: 0.23.48; `vaelx-laravel-config`: 0.23.48; `vaelx-laravel-dbapi`: 0.23.48; `vaelx-laravel-resilience`: 0.23.48; `vaults`: 0.23.48 |
| `rustls-pki-types` | `1.16.0` | `db`: 1, 1.14; `docker`: 1.7 | `age`: 1.16.0; `db`: 1.16.0; `docker`: 1.16.0; `laravel`: 1.16.0; `notification-sinks`: 1.16.0; `ospm`: 1.16.0; `ssh`: 1.16.0; `vaelx-audit`: 1.16.0; `vaelx-auth`: 1.16.0; `vaelx-laravel-config`: 1.16.0; `vaelx-laravel-dbapi`: 1.16.0; `vaelx-laravel-resilience`: 1.16.0; `vaults`: 1.16.0; `x509`: 1.16.0 |
| `saphyr` | `0.4.1` | `config`: 0.0.12; `laravel`: 0.0.12 | `config`: 0.0.12; `laravel`: 0.0.12; `vaelx-laravel-config`: 0.0.12 |
| `saphyr-parser` | `0.4.1` | `config`: 0.0.12; `laravel`: 0.0.12 | `config`: 0.0.12; `laravel`: 0.0.12; `vaelx-laravel-config`: 0.0.12 |
| `serde` | `1.0.230` | `config`: 1.0; `db`: 1, 1.0; `docker`: 1.0; `gotmpl`: 1.0; `laravel`: 1.0; `notification-sinks`: 1.0; `ospm`: 1; `vaelx-audit`: 1.0; `vaelx-auth`: 1.0; `vaelx-laravel-config`: 1.0; `vaelx-laravel-dbapi`: 1.0; `vaelx-laravel-resilience`: 1.0; `vaults`: 1 | `age`: 1.0.230; `config`: 1.0.230; `db`: 1.0.230; `docker`: 1.0.230; `env`: 1.0.230; `exec`: 1.0.229; `gotmpl`: 1.0.230; `laravel`: 1.0.229; `notification-sinks`: 1.0.230; `ospm`: 1.0.230; `ssh`: 1.0.230; `vaelx-audit`: 1.0.230; `vaelx-auth`: 1.0.230; `vaelx-laravel-config`: 1.0.230; `vaelx-laravel-dbapi`: 1.0.230; `vaelx-laravel-resilience`: 1.0.230; `vaults`: 1.0.230; `x509`: 1.0.230 |
| `serde_json` | `1.0.157` | `config`: 1.0; `db`: 1, 1.0; `docker`: 1.0; `gotmpl`: 1.0; `laravel`: 1.0; `notification-sinks`: 1.0; `ospm`: 1; `vaelx-audit`: 1.0; `vaelx-auth`: 1.0; `vaelx-laravel-dbapi`: 1.0; `vaelx-laravel-resilience`: 1.0; `vaults`: 1.0.157 | `config`: 1.0.157; `db`: 1.0.157; `docker`: 1.0.157; `gotmpl`: 1.0.157; `laravel`: 1.0.154; `notification-sinks`: 1.0.157; `ospm`: 1.0.157; `ssh`: 1.0.157; `vaelx-audit`: 1.0.157; `vaelx-auth`: 1.0.157; `vaelx-laravel-config`: 1.0.157; `vaelx-laravel-dbapi`: 1.0.157; `vaelx-laravel-resilience`: 1.0.157; `vaults`: 1.0.157 |
| `sha1` | `0.11.0` | `keepass`: 0.11.0; `laravel`: 0.10; `ssh`: 0.11.0; `vaelx-auth`: 0.10 | `config`: 0.11.0; `db`: 0.6.1; `docker`: 0.11.0; `keepass`: 0.11.0; `laravel`: 0.10.7, 0.11.0; `ssh`: 0.11.0; `vaelx-auth`: 0.10.7, 0.11.0; `vaelx-laravel-config`: 0.11.0; `vaelx-laravel-dbapi`: 0.11.0; `vaelx-laravel-resilience`: 0.11.0; `vaults`: 0.10.7, 0.11.0 |
| `sha2` | `0.11.3` | `age`: 0.11; `db`: 0.11; `docker`: 0.11; `keepass`: 0.11; `notification-sinks`: 0.10; `ospm`: 0.11; `ssh`: 0.11; `vaelx-audit`: 0.10; `vaelx-auth`: 0.10; `vaelx-laravel-resilience`: 0.10; `vaults`: 0.11; `x509`: 0.11 | `age`: 0.11.3; `config`: 0.11.3; `db`: 0.11.3; `docker`: 0.11.3; `keepass`: 0.11.3; `laravel`: 0.11.3; `notification-sinks`: 0.10.9; `ospm`: 0.11.3; `ssh`: 0.11.3; `vaelx-audit`: 0.10.9, 0.11.3; `vaelx-auth`: 0.10.9, 0.11.3; `vaelx-laravel-config`: 0.11.3; `vaelx-laravel-dbapi`: 0.11.3; `vaelx-laravel-resilience`: 0.10.9, 0.11.3; `vaults`: 0.10.9, 0.11.3; `x509`: 0.11.3 |
| `subtle` | `2.6.1` | `age`: 2.6.1; `laravel`: 2; `ssh`: 2.6.1; `vaelx-auth`: 2; `x509`: 2.6.1 | `age`: 2.6.1; `db`: 2.6.1; `docker`: 2.6.1; `laravel`: 2.6.1; `notification-sinks`: 2.6.1; `ospm`: 2.6.1; `ssh`: 2.6.1; `vaelx-audit`: 2.6.1; `vaelx-auth`: 2.6.1; `vaelx-laravel-config`: 2.6.1; `vaelx-laravel-dbapi`: 2.6.1; `vaelx-laravel-resilience`: 2.6.1; `vaults`: 2.6.1; `x509`: 2.6.1 |
| `tar` | `0.4.46` | `docker`: 0.4; `ospm`: 0.4 | `docker`: 0.4.46; `ospm`: 0.4.46 |
| `tempfile` | `3.27.0` | `config`: 3; `db`: 3, 3.24; `docker`: 3.24; `keepass`: 3.24; `laravel`: 3, 3.24; `ospm`: 3, 3.27; `ssh`: 3.24; `vaelx-auth`: 3.24; `vaelx-laravel-config`: 3.24; `vaelx-laravel-dbapi`: 3.24; `vaults`: 3 | `config`: 3.27.0; `db`: 3.27.0; `docker`: 3.27.0; `keepass`: 3.27.0; `laravel`: 3.27.0; `ospm`: 3.27.0; `ssh`: 3.27.0; `vaelx-auth`: 3.27.0; `vaelx-laravel-config`: 3.27.0; `vaelx-laravel-dbapi`: 3.27.0; `vaelx-laravel-resilience`: 3.27.0; `vaults`: 3.27.0 |
| `testcontainers` | `0.28.0` | `db`: =0.28.0; `laravel`: =0.28.0; `ospm`: =0.28.0; `ssh`: =0.28.0; `vaelx-auth`: =0.28.0; `vaults`: =0.28.0 | `db`: 0.28.0; `laravel`: 0.28.0; `ospm`: 0.28.0; `ssh`: 0.28.0; `vaelx-auth`: 0.28.0; `vaults`: 0.28.0 |
| `thiserror` | `2.0.21` | `db`: 2.0; `keepass`: 2.0; `notification-sinks`: 2; `vaelx-audit`: 2 | `age`: 2.0.21; `config`: 2.0.21; `db`: 2.0.21; `docker`: 2.0.21; `keepass`: 2.0.21; `laravel`: 1.0.69, 2.0.21; `notification-sinks`: 2.0.21; `ospm`: 2.0.18; `ssh`: 2.0.21; `vaelx-audit`: 2.0.21; `vaelx-auth`: 1.0.69, 2.0.21; `vaelx-laravel-config`: 2.0.21; `vaelx-laravel-dbapi`: 2.0.21; `vaelx-laravel-resilience`: 2.0.21; `vaults`: 2.0.21; `x509`: 2.0.21 |
| `time` | `0.3.55` | `db`: 0.2, 0.3; `keepass`: 0.3; `laravel`: 0.3; `notification-sinks`: 0.3; `vaelx-audit`: 0.3; `vaelx-auth`: 0.3; `vaelx-laravel-dbapi`: 0.3; `vaults`: 0.3; `x509`: 0.3 | `age`: 0.3.55; `config`: 0.3.55; `db`: 0.2.27, 0.3.55; `docker`: 0.3.55; `keepass`: 0.3.55; `laravel`: 0.3.55; `notification-sinks`: 0.3.55; `ospm`: 0.3.55; `ssh`: 0.3.55; `vaelx-audit`: 0.3.55; `vaelx-auth`: 0.3.55; `vaelx-laravel-config`: 0.3.55; `vaelx-laravel-dbapi`: 0.3.55; `vaelx-laravel-resilience`: 0.3.55; `vaults`: 0.3.55; `x509`: 0.3.55 |
| `tokio` | `1.54.1` | `db`: 1, 1.27, 1.47, 1.50; `docker`: 1.47; `laravel`: 1.47; `notification-sinks`: 1.47; `ssh`: 1.47; `vaelx-audit`: 1.47; `vaelx-auth`: 1.47; `vaelx-laravel-config`: 1.47; `vaelx-laravel-dbapi`: 1.47; `vaelx-laravel-resilience`: 1.47; `vaults`: 1 | `db`: 1.54.1; `docker`: 1.54.1; `laravel`: 1.54.1; `notification-sinks`: 1.54.1; `ospm`: 1.54.1; `ssh`: 1.54.1; `vaelx-audit`: 1.54.1; `vaelx-auth`: 1.54.1; `vaelx-laravel-config`: 1.54.1; `vaelx-laravel-dbapi`: 1.54.1; `vaelx-laravel-resilience`: 1.54.1; `vaults`: 1.54.1 |
| `tokio-rustls` | `0.26.6` | `db`: 0.26; `docker`: 0.26 | `db`: 0.26.6; `docker`: 0.26.6; `laravel`: 0.26.6; `notification-sinks`: 0.26.6; `ospm`: 0.26.6; `ssh`: 0.26.6; `vaelx-audit`: 0.26.6; `vaelx-auth`: 0.26.6; `vaelx-laravel-config`: 0.26.6; `vaelx-laravel-dbapi`: 0.26.6; `vaelx-laravel-resilience`: 0.26.6; `vaults`: 0.26.6 |
| `tokio-util` | `0.7.20` | `db`: 0.7; `docker`: 0.7 | `db`: 0.7.20; `docker`: 0.7.20; `laravel`: 0.7.20; `ospm`: 0.7.20; `ssh`: 0.7.20; `vaelx-audit`: 0.7.20; `vaelx-auth`: 0.7.20; `vaelx-laravel-config`: 0.7.20; `vaelx-laravel-dbapi`: 0.7.20; `vaelx-laravel-resilience`: 0.7.20; `vaults`: 0.7.20 |
| `toml` | `0.9.8` | `config`: 0.9; `laravel`: 0.9 | `config`: 0.9.12+spec-1.1.0; `laravel`: 0.9.12+spec-1.1.0; `vaelx-laravel-config`: 0.9.12+spec-1.1.0 |
| `tower` | `0.5.3` | `db`: 0.4; `vaelx-auth`: 0.5 | `db`: 0.4.13, 0.5.3; `laravel`: 0.5.3; `notification-sinks`: 0.5.3; `ospm`: 0.5.3; `ssh`: 0.5.3; `vaelx-audit`: 0.4.13; `vaelx-auth`: 0.5.3; `vaelx-laravel-config`: 0.5.3; `vaelx-laravel-dbapi`: 0.4.13, 0.5.3; `vaelx-laravel-resilience`: 0.5.3; `vaults`: 0.5.3 |
| `tracing` | `0.1.44` | `db`: 0.1; `notification-sinks`: 0.1; `vaelx-audit`: 0.1; `vaelx-auth`: 0.1; `vaults`: 0.1 | `db`: 0.1.44; `docker`: 0.1.44; `laravel`: 0.1.44; `notification-sinks`: 0.1.44; `ospm`: 0.1.44; `ssh`: 0.1.44; `vaelx-audit`: 0.1.44; `vaelx-auth`: 0.1.44; `vaelx-laravel-config`: 0.1.44; `vaelx-laravel-dbapi`: 0.1.44; `vaelx-laravel-resilience`: 0.1.44; `vaults`: 0.1.44 |
| `tracing-subscriber` | `0.3.23` | `db`: 0.3; `docker`: 0.3; `vaelx-auth`: 0.3 | `db`: 0.3.23; `docker`: 0.3.23; `laravel`: 0.3.23; `vaelx-auth`: 0.3.23; `vaelx-laravel-config`: 0.3.23; `vaelx-laravel-dbapi`: 0.3.23; `vaelx-laravel-resilience`: 0.3.23 |
| `url` | `2.5.9` | `db`: 2.5.9; `docker`: 2.5.9; `laravel`: 2.5.9; `notification-sinks`: 2.5.9; `vaelx-auth`: 2.5.9; `vaelx-laravel-dbapi`: 2.5.9; `vaults`: 2.5.9 | `db`: 2.5.9; `docker`: 2.5.9; `laravel`: 2.5.9; `notification-sinks`: 2.5.9; `ospm`: 2.5.9; `ssh`: 2.5.9; `vaelx-audit`: 2.5.9; `vaelx-auth`: 2.5.9; `vaelx-laravel-config`: 2.5.9; `vaelx-laravel-dbapi`: 2.5.9; `vaelx-laravel-resilience`: 2.5.9; `vaults`: 2.5.9 |
| `uuid` | `1.29.3` | `db`: 0.8, 1, 1.0, 1.22; `laravel`: 1; `vaelx-audit`: 1; `vaelx-auth`: 1; `vaults`: 1 | `db`: 0.8.2, 1.29.3; `laravel`: 1.29.3; `vaelx-audit`: 1.29.3; `vaelx-auth`: 1.29.3; `vaelx-laravel-config`: 1.29.3; `vaelx-laravel-dbapi`: 1.29.3; `vaelx-laravel-resilience`: 1.29.3; `vaults`: 1.29.3 |
| `webauthn-rs` | `0.6.3` | `laravel`: =0.5.5; `vaelx-auth`: 0.6.2 | `laravel`: 0.5.5; `vaelx-auth`: 0.6.3 |
| `x25519-dalek` | `3.0.0` | `age`: 3.0.0; `ssh`: 3.0.0 | `age`: 3.0.0; `docker`: 3.0.0; `ssh`: 3.0.0; `vaults`: 3.0.0 |
| `x509-parser` | `0.18.1` | `vaults`: 0.18; `x509`: 0.18.1 | `age`: 0.18.1; `db`: 0.18.1; `docker`: 0.18.1; `laravel`: 0.16.0; `ssh`: 0.18.1; `vaults`: 0.18.1; `x509`: 0.18.1 |
| `zeroize` | `1.9.2` | `age`: 1.9.2; `db`: 1.9.2; `docker`: 1.9.2; `keepass`: 1.9.2; `laravel`: 1.9.2; `notification-sinks`: 1.9.2; `ssh`: 1.9.2; `vaelx-auth`: 1.9.2; `vaults`: 1.9.2; `x509`: 1.9.2 | `age`: 1.9.2; `config`: 1.9.2; `db`: 1.9.2; `docker`: 1.9.2; `keepass`: 1.9.2; `laravel`: 1.9.2; `notification-sinks`: 1.9.2; `ospm`: 1.9.2; `ssh`: 1.9.2; `vaelx-audit`: 1.9.2; `vaelx-auth`: 1.9.2; `vaelx-laravel-config`: 1.9.2; `vaelx-laravel-dbapi`: 1.9.2; `vaelx-laravel-resilience`: 1.9.2; `vaults`: 1.9.2; `x509`: 1.9.2 |
| `zip` | `9.9.0` | `docker`: 9; `ospm`: 9.5.0 | `docker`: 9.9.0; `ospm`: 9.9.0 |
