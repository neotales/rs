# Shared Dependencies and Audit Status

Generated from workspace manifests and `Cargo.lock` files by [`tools/audit-deps.py`](tools/audit-deps.py).

## `zeroize` Status (latest on crates.io: `1.9.2`)

| Repository | Declared Requirement | `Cargo.lock` Version |
| --- | --- | --- |
| `age` | `=1.9.1` | `1.9.1` |
| `config` | (transitive) | `1.9.0` |
| `db` | `=1.9.0` | `1.9.0` |
| `docker` | `=1.9.0` | `1.9.0` |
| `keepass` | `=1.9.1` | `1.9.1` |
| `ospm` | (transitive) | `1.9.2` |
| `ssh` | `=1.9.0` | `1.9.0` |
| `vaults` | `1.9` | `1.9.1` |
| `x509` | `=1.9.1` | `1.9.1` |

## Internal `neotales-*` Dependency Versions

| Dependency Crate | Latest Published | Consumers and Declared Requirements |
| --- | --- | --- |
| `neotales-age` | `0.0.0-alpha.3` | `vaults`: =0.0.0-alpha.3 |
| `neotales-args` | `0.0.0-alpha.1` | `exec`: 0.0.0-alpha.1 |
| `neotales-config` | unpublished | `config`: 0.0.0-alpha.0 (workspace) |
| `neotales-dbapi` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace), path:../../../dbapi (workspace) |
| `neotales-dbapi-clickhouse` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-d1` | `0.0.0-alpha.1` | `db`: path:../.. (workspace) |
| `neotales-dbapi-libsql` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-macros` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-mariadb` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-mssql` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-mysql` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-postgres` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-sqlite` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-dbapi-tls` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-docker-buildkit` | `0.0.0-alpha.2` | `docker`: =0.0.0-alpha.2 (workspace) |
| `neotales-dotenv` | `0.0.0-alpha.1` | `config`: 0.0.0-alpha.1; `docker`: 0.0.0-alpha.1; `exec`: 0.0.0-alpha.1 |
| `neotales-env` | `0.0.0-alpha.1` | `config`: 0.0.0-alpha.1; `docker`: 0.0.0-alpha.1; `exec`: 0.0.0-alpha.1 |
| `neotales-exec` | `0.0.0-alpha.1` | `exec`: 0.0.0-alpha.1 (workspace) |
| `neotales-gotmpl` | `0.0.0-alpha.1` | `docker`: 0.0.0-alpha.0; `exec`: 0.0.0-alpha.1; `gotmpl`: path:../gotmpl (workspace) |
| `neotales-keepass` | `0.0.0-alpha.2` | `config`: 0.0.0-alpha.1; `keepass`: =0.0.0-alpha.2 (workspace); `vaults`: =0.0.0-alpha.2 |
| `neotales-klickhouse` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-libsql` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-migration` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-mysql-wire` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace) |
| `neotales-ospm-apt-cli` | unpublished | `ospm`: 0.0.0-alpha.0 (workspace) |
| `neotales-ospm-archive` | unpublished | `ospm`: 0.0.0-alpha.0 (workspace) |
| `neotales-ospm-core` | unpublished | `ospm`: 0.0.0-alpha.0 (workspace) |
| `neotales-ospm-github` | unpublished | `ospm`: 0.0.0-alpha.0 (workspace) |
| `neotales-ospm-release` | unpublished | `ospm`: 0.0.0-alpha.0 (workspace) |
| `neotales-resilience` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.0; `vaults`: =0.0.0-alpha.1 |
| `neotales-retry` | `0.0.0-alpha.1` | `retry`: =0.0.0-alpha.1 (workspace); `vaults`: =0.0.0-alpha.1 |
| `neotales-sprig` | `0.0.0-alpha.1` | `docker`: 0.0.0-alpha.0; `exec`: 0.0.0-alpha.1; `gotmpl`: path:../sprig (workspace) |
| `neotales-ssh` | `0.0.0-alpha.2` | `docker`: 0.0.0-alpha.0; `ssh`: path:.. (workspace) |
| `neotales-tokio-postgres` | `0.0.0-alpha.1` | `db`: =0.0.0-alpha.1 (workspace), path:.. (workspace) |
| `neotales-vaults` | unpublished | `vaults`: =0.0.0-alpha.0 (workspace) |
| `neotales-vaults-age-json` | unpublished | `vaults`: =0.0.0-alpha.0 (workspace) |
| `neotales-vaults-core` | unpublished | `vaults`: =0.0.0-alpha.0 (workspace) |
| `neotales-vaults-local-crypto` | unpublished | `vaults`: =0.0.0-alpha.0 (workspace) |
| `neotales-vaults-local-json` | unpublished | `vaults`: =0.0.0-alpha.0 (workspace) |
| `neotales-x509` | `0.0.0-alpha.3` | `age`: 0.0.0-alpha.3; `ssh`: 0.0.0-alpha.1; `vaults`: =0.0.0-alpha.3 |

## Shared External Dependencies (2 or more repos)

| Crate | Latest Stable | Declared Across Repos | `Cargo.lock` Versions Across Repos |
| --- | --- | --- | --- |
| `aes` | `0.9.4` | `age`: 0.9.2; `keepass`: 0.9.2; `ssh`: 0.9.2; `vaults`: 0.8; `x509`: 0.9.2 | `age`: 0.9.4; `config`: 0.9.4; `docker`: 0.9.4; `keepass`: 0.9.4; `ssh`: 0.9.4; `vaults`: 0.8.4, 0.9.4; `x509`: 0.9.4 |
| `aes-gcm` | `0.11.1` | `ssh`: 0.11.1; `vaults`: 0.10 | `docker`: 0.11.1; `ssh`: 0.11.1; `vaults`: 0.10.3 |
| `base64` | `0.23.1` | `age`: 0.22; `db`: 0.21; `docker`: 0.22; `keepass`: 0.22; `ssh`: 0.22; `vaults`: 0.22; `x509`: 0.22 | `age`: 0.22.1, 0.23.1; `config`: 0.22.1; `db`: 0.21.7, 0.22.1, 0.23.1; `docker`: 0.22.1, 0.23.1; `keepass`: 0.22.1; `ospm`: 0.22.1, 0.23.1; `ssh`: 0.22.1, 0.23.1; `vaults`: 0.22.1, 0.23.1; `x509`: 0.22.1, 0.23.1 |
| `bytes` | `1.12.2` | `db`: 1, 1.11; `docker`: 1 | `db`: 1.12.2; `docker`: 1.12.2; `ospm`: 1.12.2; `retry`: 1.12.2; `ssh`: 1.12.2; `vaults`: 1.12.2 |
| `cbc` | `0.2.1` | `age`: 0.2.1; `keepass`: 0.2.1; `vaults`: 0.1 | `age`: 0.2.1; `config`: 0.2.1; `keepass`: 0.2.1; `vaults`: 0.1.2, 0.2.1 |
| `chacha20` | `0.10.2` | `keepass`: 0.10.2; `ssh`: 0.10.2 | `age`: 0.10.2; `config`: 0.10.2; `db`: 0.10.2; `docker`: 0.10.2; `keepass`: 0.10.2; `ospm`: 0.10.2; `ssh`: 0.10.2; `vaults`: 0.10.2 |
| `ctr` | `0.10.1` | `age`: 0.10.1; `ssh`: 0.10.1; `x509`: 0.10.1 | `age`: 0.10.1; `docker`: 0.10.1; `ssh`: 0.10.1; `vaults`: 0.10.1, 0.9.2; `x509`: 0.10.1 |
| `des` | `0.9.0` | `age`: 0.9.0; `ssh`: 0.9.0 | `age`: 0.9.0; `docker`: 0.9.0; `ssh`: 0.9.0; `vaults`: 0.9.0 |
| `ed25519-dalek` | `3.0.0` | `age`: 3.0.0; `ssh`: 3.0.0; `x509`: 3.0.0 | `age`: 3.0.0; `docker`: 3.0.0; `ssh`: 3.0.0; `vaults`: 3.0.0; `x509`: 3.0.0 |
| `flate2` | `1.1.11` | `keepass`: 1.1; `ospm`: 1; `ssh`: 1.1 | `config`: 1.1.11; `docker`: 1.1.11; `keepass`: 1.1.11; `ospm`: 1.1.11; `ssh`: 1.1.11; `vaults`: 1.1.11 |
| `futures-core` | `0.3.34` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.34; `docker`: 0.3.34; `ospm`: 0.3.34; `ssh`: 0.3.34; `vaults`: 0.3.34 |
| `futures-util` | `0.3.34` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.34; `docker`: 0.3.34; `ospm`: 0.3.34; `ssh`: 0.3.34; `vaults`: 0.3.34 |
| `getrandom` | `0.4.3` | `age`: 0.3, 0.4; `db`: 0.3; `docker`: 0.3; `exec`: 0.2; `keepass`: 0.3; `ssh`: 0.3; `vaults`: 0.3, 0.4; `x509`: 0.4 | `age`: 0.2.17, 0.3.4, 0.4.3; `config`: 0.3.4, 0.4.3; `db`: 0.2.17, 0.3.4, 0.4.3; `docker`: 0.2.17, 0.3.4, 0.4.3; `exec`: 0.2.17; `keepass`: 0.3.4, 0.4.3; `ospm`: 0.2.17, 0.3.4, 0.4.3; `ssh`: 0.2.17, 0.3.4, 0.4.3; `vaults`: 0.2.17, 0.3.4, 0.4.3; `x509`: 0.2.17, 0.4.3 |
| `hmac` | `0.13.0` | `age`: 0.13.0; `keepass`: 0.13.0; `ssh`: 0.13.0; `vaults`: 0.12 | `age`: 0.13.0; `config`: 0.13.0; `db`: 0.13.0; `docker`: 0.13.0; `keepass`: 0.13.0; `ssh`: 0.13.0; `vaults`: 0.12.1, 0.13.0; `x509`: 0.13.0 |
| `http` | `1.6.0` | `db`: 1; `docker`: 1; `retry`: 1 | `db`: 1.5.0; `docker`: 1.5.0; `ospm`: 1.5.0; `retry`: 1.5.0; `ssh`: 1.5.0; `vaults`: 1.5.0 |
| `http-body-util` | `0.1.5` | `db`: 0.1; `docker`: 0.1 | `db`: 0.1.5; `docker`: 0.1.5; `ospm`: 0.1.5; `ssh`: 0.1.5; `vaults`: 0.1.5 |
| `hyper` | `1.13.0` | `db`: 1; `docker`: 1.3 | `db`: 1.12.0; `docker`: 1.12.0; `ospm`: 1.12.0; `ssh`: 1.12.0; `vaults`: 1.12.0 |
| `hyper-util` | `0.1.21` | `db`: 0.1; `docker`: 0.1.5 | `db`: 0.1.20; `docker`: 0.1.21; `ospm`: 0.1.21; `ssh`: 0.1.21; `vaults`: 0.1.21 |
| `indexmap` | `2.14.2` | `args`: 2; `db`: 2.13; `docker`: 2.12; `dotenv`: 2.12; `env`: 2.12 | `args`: 2.14.2; `config`: 2.14.2; `db`: 1.9.3, 2.14.2; `docker`: 2.14.2; `dotenv`: 2.12.0; `env`: 2.14.2; `exec`: 2.14.2; `ospm`: 1.9.3, 2.14.2; `ssh`: 1.9.3, 2.14.2; `vaults`: 1.9.3, 2.14.2 |
| `log` | `0.4.35` | `db`: 0.4; `docker`: 0.4 | `db`: 0.4.35; `docker`: 0.4.35; `keepass`: 0.4.35; `ospm`: 0.4.35; `ssh`: 0.4.35; `vaults`: 0.4.35 |
| `ml-dsa` | `0.1.2` | `ssh`: =0.1.2; `x509`: =0.1.2 | `age`: 0.1.2; `docker`: 0.1.2; `ssh`: 0.1.2; `vaults`: 0.1.2; `x509`: 0.1.2 |
| `p256` | `0.14.0` | `age`: 0.14.0; `ssh`: 0.14.0; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `p384` | `0.14.0` | `ssh`: 0.14.0; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `p521` | `0.14.0` | `ssh`: 0.14.0; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `percent-encoding` | `2.3.2` | `db`: 2.0; `vaults`: 2 | `db`: 2.3.2; `docker`: 2.3.2; `ospm`: 2.3.2; `ssh`: 2.3.2; `vaults`: 2.3.2 |
| `rcgen` | `0.14.10` | `db`: 0.14.7, =0.14.10; `docker`: 0.14.7; `vaults`: 0.14; `x509`: 0.14.7 | `age`: 0.14.10; `db`: 0.14.10; `docker`: 0.14.10; `ssh`: 0.14.10; `vaults`: 0.14.10; `x509`: 0.14.10 |
| `regex` | `1.13.2` | `args`: 1; `docker`: 1; `ospm`: 1 | `args`: 1.13.2; `config`: 1.13.2; `db`: 1.13.2; `docker`: 1.13.2; `exec`: 1.13.2; `ospm`: 1.12.4; `ssh`: 1.13.2; `vaults`: 1.13.2 |
| `rsa` | `0.10.0` | `age`: 0.10.0; `docker`: 0.9.10; `ssh`: 0.9.10; `vaults`: 0.10; `x509`: 0.10.0 | `age`: 0.10.0; `docker`: 0.9.10; `ssh`: 0.9.10; `vaults`: 0.10.0; `x509`: 0.10.0 |
| `rusqlite` | `0.43.0` | `db`: 0.43; `vaults`: 0.43 | `db`: 0.43.0; `vaults`: 0.43.0 |
| `rustix` | `1.1.6` | `db`: 1.1; `docker`: 1.1.6; `exec`: 1.1; `ssh`: =1.1.6 | `config`: 1.1.6; `db`: 1.1.6; `docker`: 1.1.6; `exec`: 1.1.6; `keepass`: 1.1.6; `ospm`: 1.1.6; `ssh`: 1.1.6; `vaults`: 1.1.6 |
| `rustls` | `0.23.48` | `db`: 0.23, 0.23.46, =0.23.46; `docker`: 0.23 | `db`: 0.23.46; `docker`: 0.23.46; `ospm`: 0.23.46; `ssh`: 0.23.46; `vaults`: 0.23.46 |
| `rustls-pki-types` | `1.16.0` | `db`: 1, 1.14; `docker`: 1.7 | `age`: 1.16.0; `db`: 1.16.0; `docker`: 1.16.0; `ospm`: 1.16.0; `ssh`: 1.16.0; `vaults`: 1.16.0; `x509`: 1.16.0 |
| `serde` | `1.0.229` | `config`: 1.0; `db`: 1, 1.0; `docker`: 1.0; `gotmpl`: 1.0; `ospm`: 1; `vaults`: 1 | `age`: 1.0.229; `config`: 1.0.229; `db`: 1.0.229; `docker`: 1.0.229; `env`: 1.0.229; `exec`: 1.0.229; `gotmpl`: 1.0.229; `ospm`: 1.0.229; `ssh`: 1.0.229; `vaults`: 1.0.229; `x509`: 1.0.229 |
| `serde_json` | `1.0.154` | `config`: 1.0; `db`: 1, 1.0; `docker`: 1.0; `gotmpl`: 1.0; `ospm`: 1, 1.0; `vaults`: 1 | `config`: 1.0.154; `db`: 1.0.154; `docker`: 1.0.154; `gotmpl`: 1.0.154; `ospm`: 1.0.154; `ssh`: 1.0.154; `vaults`: 1.0.154 |
| `sha1` | `0.11.0` | `keepass`: 0.11.0; `ssh`: 0.11.0 | `config`: 0.11.0; `db`: 0.6.1; `docker`: 0.11.0; `keepass`: 0.11.0; `ssh`: 0.11.0; `vaults`: 0.10.7, 0.11.0 |
| `sha2` | `0.11.3` | `age`: 0.11; `db`: 0.10; `docker`: 0.10; `keepass`: 0.11; `ospm`: 0.10; `ssh`: 0.11; `vaults`: 0.10; `x509`: 0.11 | `age`: 0.11.3; `config`: 0.11.1; `db`: 0.10.9, 0.11.0; `docker`: 0.10.9, 0.11.1; `keepass`: 0.11.1; `ospm`: 0.10.9; `ssh`: 0.10.9, 0.11.1; `vaults`: 0.10.9, 0.11.1; `x509`: 0.11.1 |
| `subtle` | `2.6.1` | `age`: 2.6.1; `ssh`: 2.6.1; `x509`: 2.6.1 | `age`: 2.6.1; `db`: 2.6.1; `docker`: 2.6.1; `ospm`: 2.6.1; `ssh`: 2.6.1; `vaults`: 2.6.1; `x509`: 2.6.1 |
| `tar` | `0.4.46` | `docker`: 0.4; `ospm`: 0.4 | `docker`: 0.4.46; `ospm`: 0.4.46 |
| `tempfile` | `3.27.0` | `config`: 3; `db`: 3, 3.24; `docker`: 3.24; `keepass`: 3.24; `ospm`: 3, 3.27; `ssh`: 3.24; `vaults`: 3 | `config`: 3.27.0; `db`: 3.27.0; `docker`: 3.27.0; `keepass`: 3.27.0; `ospm`: 3.27.0; `ssh`: 3.27.0; `vaults`: 3.27.0 |
| `testcontainers` | `0.28.0` | `db`: =0.28.0; `ospm`: =0.28.0; `ssh`: =0.28.0; `vaults`: =0.28.0 | `db`: 0.28.0; `ospm`: 0.28.0; `ssh`: 0.28.0; `vaults`: 0.28.0 |
| `thiserror` | `2.0.21` | `db`: 1, 2.0; `keepass`: 2.0 | `age`: 2.0.21; `config`: 2.0.21; `db`: 1.0.69, 2.0.21; `docker`: 2.0.21; `keepass`: 2.0.21; `ospm`: 2.0.18; `ssh`: 2.0.21; `vaults`: 2.0.21; `x509`: 2.0.21 |
| `time` | `0.3.55` | `db`: 0.3; `keepass`: 0.3; `vaults`: 0.3; `x509`: 0.3 | `age`: 0.3.55; `config`: 0.3.55; `db`: 0.2.27, 0.3.47; `docker`: 0.3.55; `keepass`: 0.3.55; `ospm`: 0.3.55; `ssh`: 0.3.55; `vaults`: 0.3.55; `x509`: 0.3.55 |
| `tokio` | `1.54.1` | `db`: 1, 1.27, 1.47, 1.50; `docker`: 1.47; `ssh`: 1.47; `vaults`: 1 | `db`: 1.53.3; `docker`: 1.54.1; `ospm`: 1.54.1; `ssh`: 1.54.1; `vaults`: 1.54.1 |
| `tokio-rustls` | `0.26.6` | `db`: 0.26; `docker`: 0.26 | `db`: 0.26.6; `docker`: 0.26.6; `ospm`: 0.26.6; `ssh`: 0.26.6; `vaults`: 0.26.6 |
| `tokio-util` | `0.7.20` | `db`: 0.7; `docker`: 0.7 | `db`: 0.7.19; `docker`: 0.7.20; `ospm`: 0.7.20; `ssh`: 0.7.20; `vaults`: 0.7.20 |
| `tracing` | `0.1.44` | `db`: 0.1; `vaults`: 0.1 | `db`: 0.1.44; `docker`: 0.1.44; `ospm`: 0.1.44; `ssh`: 0.1.44; `vaults`: 0.1.44 |
| `tracing-subscriber` | `0.3.23` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.23; `docker`: 0.3.23 |
| `url` | `2.5.9` | `db`: 2.5.9; `docker`: 2.5; `vaults`: 2 | `db`: 2.5.9; `docker`: 2.5.9; `ospm`: 2.5.9; `ssh`: 2.5.9; `vaults`: 2.5.9 |
| `uuid` | `1.29.3` | `db`: 1, 1.22; `vaults`: 1 | `db`: 0.8.2, 1.26.1; `vaults`: 1.29.3 |
| `x25519-dalek` | `3.0.0` | `age`: 3.0.0; `ssh`: 3.0.0 | `age`: 3.0.0; `docker`: 3.0.0; `ssh`: 3.0.0; `vaults`: 3.0.0 |
| `zeroize` | `1.9.2` | `age`: =1.9.1; `db`: =1.9.0; `docker`: =1.9.0; `keepass`: =1.9.1; `ssh`: =1.9.0; `vaults`: 1.9; `x509`: =1.9.1 | `age`: 1.9.1; `config`: 1.9.0; `db`: 1.9.0; `docker`: 1.9.0; `keepass`: 1.9.1; `ospm`: 1.9.2; `ssh`: 1.9.0; `vaults`: 1.9.1; `x509`: 1.9.1 |
| `zip` | `9.9.0` | `docker`: 9; `ospm`: 9.5.0 | `docker`: 9.8.1; `ospm`: 9.8.1 |
