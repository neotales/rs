# Shared Dependencies and Audit Status

Generated from workspace manifests, `Cargo.lock` files, and [`DEPENDENCY-POLICY.toml`](DEPENDENCY-POLICY.toml) by [`tools/audit-deps.vts`](tools/audit-deps.vts).

## `zeroize` Status (latest on crates.io: `1.9.2`)

| Repository | Declared Requirement | `Cargo.lock` Version |
| --- | --- | --- |
| `age` | `1.9.2` | `1.9.2` |
| `config` | (transitive) | `1.9.2` |
| `db` | `1.9.2` | `1.9.2` |
| `docker` | `1.9.2` | `1.9.2` |
| `keepass` | `1.9.2` | `1.9.2` |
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

## Tracked Bounded Ranges (0.x)

| Crate | Policy Range | Latest Stable | Target Repos | Declared In Repos | Cap Status | Reason |
| --- | --- | --- | --- | --- | --- | --- |
| `base64` | `>=0.22, <0.24` | `0.23.1` | `db`, `notification-sinks`, `vaults` | `db`: >=0.22, <0.24; `notification-sinks`: >=0.22, <0.24; `vaults`: >=0.22, <0.24 | OK (< `0.24.0`) | Private implementation Engine API identical across 0.22 and 0.23; avoids cross-repo duplicate compilation |
| `getrandom` | `>=0.3, <0.5` | `0.4.4` | `db`, `notification-sinks`, `vaults` | `db`: >=0.3, <0.5; `notification-sinks`: >=0.3, <0.5; `vaults`: >=0.3, <0.5 | OK (< `0.5.0`) | getrandom::fill is identical across 0.3 and 0.4 |
| `metrics` | `>=0.23.1, <0.25` | `0.25.1` | `vaults` | `vaults`: >=0.23.1, <0.25 | LAG (`0.25.1` >= `0.25.0`) | Global metrics recorder crate; 0.23.0 fails on Rust 1.100, 0.23.1..0.24.x verified |
| `rusqlite` | `>=0.41, <0.45` | `0.44.0` | `db`, `vaults` | `db`: >=0.41, <0.45; `vaults`: >=0.41, <0.45 | OK (< `0.45.0`) | libsqlite3-sys declares unversioned links = "sqlite3"; >=0.41 enforces RUSTSEC-2026-0459 fix (libsqlite3-sys >=0.39.0) and <0.45 covers all verified 0.41..0.44 minors |
| `tower` | `>=0.4, <0.6` | `0.5.3` | `db` | `db`: >=0.4, <0.6 | OK (< `0.6.0`) | Both tower 0.4 and 0.5 re-export tower-service ^0.3 Service; unifies neotales-libsql with tower 0.5 consumers |

## Native links Crates

| Crate | `links` Value | Kind | Locked Versions Across Repos |
| --- | --- | --- | --- |
| `aws-lc-rs` | `aws_lc_rs_1_20_0_sys` | version-suffixed | `db`: 1.20.0; `notification-sinks`: 1.20.0; `ospm`: 1.20.0; `vaelx-audit`: 1.20.0; `vaelx-auth`: 1.20.0; `vaelx-laravel-dbapi`: 1.20.0; `vaults`: 1.20.0 |
| `aws-lc-sys` | `aws_lc_0_48_0` | version-suffixed | `db`: 0.48.0; `notification-sinks`: 0.48.0; `ospm`: 0.48.0; `vaelx-audit`: 0.48.0; `vaelx-auth`: 0.48.0; `vaelx-laravel-dbapi`: 0.48.0; `vaults`: 0.48.0 |
| `libsqlite3-sys` | `sqlite3` | unversioned | `db`: 0.41.0; `vaelx-audit`: 0.41.0; `vaelx-auth`: 0.41.0; `vaelx-laravel-dbapi`: 0.41.0; `vaelx-laravel-resilience`: 0.41.0; `vaults`: 0.41.0 |
| `lz4-sys` | `lz4` | unversioned | `db`: 1.11.1+lz4-1.10.0 |
| `lzma-sys` | `lzma` | unversioned | `ospm`: 0.1.20 |
| `rayon-core` | `rayon-core` | unversioned | `keepass`: 1.13.0 |
| `ring` | `ring_core_0_17_14_` | version-suffixed | `db`: 0.17.14; `docker`: 0.17.14; `notification-sinks`: 0.17.14; `ospm`: 0.17.14; `ssh`: 0.17.14; `vaelx-audit`: 0.17.14; `vaelx-auth`: 0.17.14; `vaelx-laravel-config`: 0.17.14; `vaelx-laravel-dbapi`: 0.17.14; `vaelx-laravel-resilience`: 0.17.14; `vaults`: 0.17.14 |
| `wasm-bindgen-shared` | `wasm_bindgen` | unversioned | `db`: 0.2.130; `docker`: 0.2.130; `notification-sinks`: 0.2.130; `ospm`: 0.2.130; `ssh`: 0.2.130; `vaelx-audit`: 0.2.130; `vaelx-auth`: 0.2.130; `vaelx-laravel-config`: 0.2.130; `vaelx-laravel-dbapi`: 0.2.130; `vaelx-laravel-resilience`: 0.2.130; `vaults`: 0.2.130 |

## Security and Soundness Floors

| Crate | Min Version | Advisory / Basis | Below-Floor Declarations | Reason |
| --- | --- | --- | --- | --- |
| `bcrypt` | `0.19.2` | RUSTSEC-2026-0199 | all compliant | RUSTSEC-2026-0199 (UTF-8 panic DoS) fixed in >=0.19.2 |
| `chacha20` | `0.10.2` | soundness | all compliant | SSE4.1-in-SSE2 intrinsic fix in >=0.10.2 |
| `hpke` | `0.15.2` | API / correctness | all compliant | XWingRejectNonContrib added in >=0.15.2 |
| `lettre` | `0.11.26` | RUSTSEC-2026-0665..0669 | all compliant | RUSTSEC-2026-0665..0669 (SMTP/address CVEs) fixed in >=0.11.26 |
| `memmap2` | `0.9.11` | RUSTSEC-2026-0186 | all compliant | RUSTSEC-2026-0186 (MmapMut pointer-arithmetic unsoundness) fixed in >=0.9.11 |
| `module-lattice` | `0.2.6` | API / soundness floor | all compliant | ml-dsa 0.1.3 minimum floor >=0.2.6 |
| `p521` | `0.14.1` | RUSTSEC-2026-0662 | all compliant | RUSTSEC-2026-0662 (ECDSA nonce reuse / key recovery) fixed in >=0.14.1 (0.14.0 yanked) |
| `region` | `4.0.1` | build fix | all compliant | mach2 range fix in >=4.0.1 |
| `rustix` | `1.1.6` | RUSTSEC-2026-0486 | all compliant | RUSTSEC-2026-0486 (xattr uninitialized-memory unsoundness) fixed in >=1.1.6 |
| `rustls` | `0.23.46` | RUSTSEC-2026-0346..0349 | `docker`: 0.23; `vaelx-laravel-resilience`: 0.23 | RUSTSEC-2026-0346..0349 fixed in >=0.23.46 |
| `saphyr-parser` | `0.4.1` | correctness | `config`: 0.0.12 | empty-key and block-scalar fixes in >=0.4.1 |
| `serde_json` | `1.0.157` | RUSTSEC-2026-0649/0650 | `config`: 1.0; `db`: 1.0; `docker`: 1.0; `exec`: 1; `gotmpl`: 1.0; `ospm`: 1; `vaelx-audit`: 1.0; `vaelx-auth`: 1.0; `vaelx-laravel-dbapi`: 1.0; `vaelx-laravel-resilience`: 1.0 | RUSTSEC-2026-0649/0650 fixed in >=1.0.157 |
| `time` | `0.3.47` | RUSTSEC-2026-0009 | `db`: 0.2; `docker`: 0.3; `keepass`: 0.3; `vaelx-audit`: 0.3; `vaelx-auth`: 0.3; `vaelx-laravel-dbapi`: 0.3; `x509`: 0.3 | RUSTSEC-2026-0009 fixed in >=0.3.47 |
| `url` | `2.5.9` | RUSTSEC-2026-0592 | all compliant | RUSTSEC-2026-0592 (Url::origin() stack overflow DoS) fixed in >=2.5.9 |
| `zeroize` | `1.9.2` | soundness / secret redaction | all compliant | Zeroizing::Debug redaction in >=1.9.1; black_box in 1.9.2 |

## Allowed External Exact Pins (=) and Public-API 0.x Locks

### Allowed External Exact Pins (`=`)

| Crate | Spec | Repos | Reason |
| --- | --- | --- | --- |
| `sntrup-kem` | `=0.1.0-rc.0` | `ssh` | Unstabilized prerelease RC behind opt-in sntrup feature |
| `wasm-bindgen` | `=0.2.130` | `db` | Detached unshipped D1 wasm test harnesses must match CI wasm-bindgen-cli 0.2.130 |
| `wasm-bindgen-futures` | `=0.4.80` | `db` | Detached unshipped D1 wasm test harnesses paired with wasm-bindgen 0.2.130 |

### Public-API `0.x` Locks

| Crate | Locked Minor | Repos | Exposed Public Symbols |
| --- | --- | --- | --- |
| `axum` | `0.8` | `vaelx-auth` | axum::Router |
| `hyper-util` | `0.1` | `docker` | hyper_util::rt::TokioIo |
| `laravel-rust` | `0.2` | `vaelx-auth`, `vaelx-laravel-config`, `vaelx-laravel-dbapi`, `vaelx-laravel-resilience` | laravel_rust traits/types |
| `libloading` | `0.9` | `ospm` | libloading::Error |
| `reqwest` | `0.13` | `ospm`, `vaelx-laravel-resilience` | reqwest::Error, reqwest::StatusCode, reqwest::Client |
| `rsa` | `0.10` | `ssh` | rsa::PublicKey, rsa::PrivateKey |
| `time` | `0.3` | `vaelx-audit`, `vaelx-auth` | time::OffsetDateTime, time::Duration |

## Internal `neotales-*` / `vaelx-*` Dependency Versions

| Dependency Crate | Latest Published | Consumers and Declared Requirements |
| --- | --- | --- |
| `neotales-age` | `0.1.0` | `vaults`: 0.1 |
| `neotales-args` | `0.1.0` | `exec`: 0.1 |
| `neotales-config` | `0.1.0` | `config`: =0.1.0; `vaelx-laravel-config`: 0.1.0 |
| `neotales-config-keepass` | `0.1.0` | `vaelx-laravel-config`: 0.1.0 |
| `neotales-dbapi` | `0.1.2` | `db`: =0.1.2, path:../../../dbapi, path:../../dbapi; `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-clickhouse` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0 |
| `neotales-dbapi-d1` | `0.1.2` | `db`: path:.., path:../..; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-libsql` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-macros` | `0.1.2` | `db`: =0.1.2, path:../../dbapi-macros |
| `neotales-dbapi-mariadb` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-mssql` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-mysql` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-postgres` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-sqlite` | `0.1.2` | `db`: =0.1.2; `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-dbapi-tls` | `0.1.2` | `db`: =0.1.2 |
| `neotales-docker-buildkit` | `0.1.0` | `docker`: =0.1.0 |
| `neotales-dotenv` | `0.1.0` | `config`: 0.1.0; `docker`: 0.1; `exec`: 0.1 |
| `neotales-env` | `0.1.0` | `config`: 0.1.0; `docker`: 0.1; `exec`: 0.1 |
| `neotales-exec` | `0.1.2` | `exec`: =0.1.2; `ospm`: 0.1; `vaults`: 0.1 |
| `neotales-gotmpl` | `0.1.0` | `docker`: 0.1; `gotmpl`: =0.1.0 |
| `neotales-keepass` | `0.1.0` | `config`: 0.1.0; `keepass`: =0.1.0; `vaults`: 0.1 |
| `neotales-klickhouse` | `0.1.2` | `db`: =0.1.2 |
| `neotales-libsql` | `0.1.2` | `db`: =0.1.2 |
| `neotales-migration` | `0.1.2` | `db`: =0.1.2, path:../../migration; `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-migration-libsql` | `0.1.2` | `vaelx-audit`: 0.1.0; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-migration-mariadb` | `0.1.2` | `vaelx-audit`: 0.1.0; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-migration-mssql` | `0.1.2` | `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-migration-mysql` | `0.1.2` | `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-migration-postgres` | `0.1.2` | `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-migration-sqlite` | `0.1.2` | `vaelx-audit`: 0.1.0; `vaelx-auth`: 0.1.1; `vaelx-laravel-dbapi`: 0.1.0 |
| `neotales-mysql-wire` | `0.1.2` | `db`: =0.1.2 |
| `neotales-ospm-archives` | `0.1.0` | `ospm`: =0.1.0 |
| `neotales-ospm-core` | `0.1.0` | `ospm`: =0.1.0 |
| `neotales-ospm-lang-tools` | `0.1.0` | `ospm`: =0.1.0 |
| `neotales-ospm-linux` | `0.1.0` | `ospm`: =0.1.0 |
| `neotales-ospm-unix` | `0.1.0` | `ospm`: =0.1.0 |
| `neotales-ospm-windows` | `0.1.0` | `ospm`: =0.1.0 |
| `neotales-resilience` | `0.1.0` | `db`: 0.1; `vaelx-laravel-resilience`: 0.1.0; `vaults`: 0.1 |
| `neotales-resilience-http` | `0.1.0` | `notification-sinks`: 0.1; `vaelx-laravel-resilience`: 0.1.0 |
| `neotales-retry` | `0.1.0` | `db`: 0.1; `notification-sinks`: 0.1; `retry`: =0.1.0; `vaelx-audit`: 0.1.0; `vaelx-laravel-resilience`: 0.1.0; `vaults`: 0.1 |
| `neotales-sprig` | `0.1.0` | `docker`: 0.1; `gotmpl`: =0.1.0 |
| `neotales-ssh` | `0.1.0` | `docker`: 0.1; `ssh`: path:.. |
| `neotales-tokio-postgres` | `0.1.2` | `db`: =0.1.2, path:.. |
| `neotales-x509` | `0.1.0` | `age`: 0.1.0; `docker`: 0.1; `ssh`: 0.1; `vaults`: 0.1 |
| `vaelx-audit` | `0.1.0` | `vaelx-audit`: =0.1.0 |
| `vaelx-audit-core` | `0.1.0` | `vaelx-audit`: =0.1.0 |
| `vaelx-auth` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-auth-core` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-auth-store-mssql` | `0.1.0` | `vaelx-auth`: =0.1.0, path:. |
| `vaelx-auth-store-mysql` | `0.1.0` | `vaelx-auth`: =0.1.0, path:. |
| `vaelx-auth-store-postgres` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-auth-store-sqlite` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-auth-verify` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-axum-auth` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-laravel-auth` | `0.1.0` | `vaelx-auth`: =0.1.0 |
| `vaelx-laravel-dbapi` | `0.1.0` | `vaelx-auth`: 0.1.0; `vaelx-laravel-resilience`: 0.1.0 |

## Shared External Dependencies (2 or more repos)

| Crate | Latest Stable | Declared Across Repos | `Cargo.lock` Versions Across Repos |
| --- | --- | --- | --- |
| `aes` | `0.9.4` | `age`: 0.9.4; `keepass`: 0.9.4; `ssh`: 0.9.4; `vaults`: 0.9; `x509`: 0.9.4 | `age`: 0.9.4; `config`: 0.9.4; `docker`: 0.9.4; `keepass`: 0.9.4; `ssh`: 0.9.4; `vaelx-auth`: 0.9.4; `vaelx-laravel-config`: 0.9.4; `vaelx-laravel-dbapi`: 0.9.4; `vaelx-laravel-resilience`: 0.9.4; `vaults`: 0.9.4; `x509`: 0.9.4 |
| `aes-gcm` | `0.11.1` | `ssh`: 0.11.1; `vaelx-auth`: 0.11.1; `vaults`: 0.11 | `docker`: 0.11.1; `ssh`: 0.11.1; `vaelx-auth`: 0.11.1; `vaelx-laravel-config`: 0.11.1; `vaelx-laravel-dbapi`: 0.11.1; `vaelx-laravel-resilience`: 0.11.1; `vaults`: 0.11.1 |
| `argon2` | `0.6.0` | `keepass`: 0.6.0; `vaelx-auth`: 0.6; `vaults`: 0.6 | `config`: 0.6.0; `keepass`: 0.6.0; `vaelx-auth`: 0.6.0; `vaelx-laravel-config`: 0.6.0; `vaults`: 0.6.0 |
| `async-trait` | `0.1.92` | `db`: 0.1; `notification-sinks`: 0.1; `vaelx-audit`: 0.1; `vaelx-auth`: 0.1 | `db`: 0.1.92; `notification-sinks`: 0.1.92; `ospm`: 0.1.92; `ssh`: 0.1.92; `vaelx-audit`: 0.1.92; `vaelx-auth`: 0.1.92; `vaelx-laravel-dbapi`: 0.1.92; `vaults`: 0.1.92 |
| `axum` | `0.8.9` | `notification-sinks`: 0.8; `vaelx-auth`: 0.8 | `db`: 0.8.9; `notification-sinks`: 0.8.9; `ospm`: 0.8.9; `ssh`: 0.8.9; `vaelx-auth`: 0.8.9; `vaelx-laravel-config`: 0.8.9; `vaelx-laravel-dbapi`: 0.8.9; `vaelx-laravel-resilience`: 0.8.9; `vaults`: 0.8.9 |
| `base64` | `0.23.1` | `age`: 0.23; `db`: >=0.22, <0.24; `docker`: 0.23; `keepass`: 0.23; `notification-sinks`: >=0.22, <0.24; `ssh`: 0.23; `vaelx-auth`: 0.22; `vaelx-laravel-config`: 0.22; `vaelx-laravel-dbapi`: 0.22; `vaelx-laravel-resilience`: 0.22; `vaults`: >=0.22, <0.24; `x509`: 0.23 | `age`: 0.23.1; `config`: 0.23.1; `db`: 0.21.7, 0.22.1, 0.23.1; `docker`: 0.23.1; `keepass`: 0.23.1; `notification-sinks`: 0.23.1; `ospm`: 0.22.1, 0.23.1; `ssh`: 0.22.1, 0.23.1; `vaelx-audit`: 0.21.7, 0.23.1; `vaelx-auth`: 0.21.7, 0.22.1, 0.23.1; `vaelx-laravel-config`: 0.22.1, 0.23.1; `vaelx-laravel-dbapi`: 0.21.7, 0.22.1, 0.23.1; `vaelx-laravel-resilience`: 0.22.1, 0.23.1; `vaults`: 0.22.1, 0.23.1; `x509`: 0.23.1 |
| `bytes` | `1.12.2` | `db`: 1; `docker`: 1 | `db`: 1.12.2; `docker`: 1.12.2; `notification-sinks`: 1.12.2; `ospm`: 1.12.2; `retry`: 1.12.2; `ssh`: 1.12.2; `vaelx-audit`: 1.12.2; `vaelx-auth`: 1.12.2; `vaelx-laravel-config`: 1.12.2; `vaelx-laravel-dbapi`: 1.12.2; `vaelx-laravel-resilience`: 1.12.2; `vaults`: 1.12.2 |
| `cbc` | `0.2.1` | `age`: 0.2.1; `keepass`: 0.2.1; `vaults`: 0.2 | `age`: 0.2.1; `config`: 0.2.1; `keepass`: 0.2.1; `vaelx-auth`: 0.2.1; `vaelx-laravel-config`: 0.2.1; `vaelx-laravel-dbapi`: 0.2.1; `vaelx-laravel-resilience`: 0.2.1; `vaults`: 0.2.1 |
| `chacha20` | `0.10.2` | `keepass`: 0.10.2; `ssh`: 0.10.2 | `age`: 0.10.2; `config`: 0.10.2; `db`: 0.10.2; `docker`: 0.10.2; `keepass`: 0.10.2; `notification-sinks`: 0.10.2; `ospm`: 0.10.2; `ssh`: 0.10.2; `vaelx-audit`: 0.10.2; `vaelx-auth`: 0.10.2; `vaelx-laravel-config`: 0.10.2; `vaelx-laravel-dbapi`: 0.10.2; `vaults`: 0.10.2 |
| `ctr` | `0.10.1` | `age`: 0.10.1; `ssh`: 0.10.1; `x509`: 0.10.1 | `age`: 0.10.1; `docker`: 0.10.1; `ssh`: 0.10.1; `vaelx-auth`: 0.10.1; `vaelx-laravel-config`: 0.10.1; `vaelx-laravel-dbapi`: 0.10.1; `vaelx-laravel-resilience`: 0.10.1; `vaults`: 0.10.1; `x509`: 0.10.1 |
| `des` | `0.9.0` | `age`: 0.9.0; `ssh`: 0.9.0 | `age`: 0.9.0; `ssh`: 0.9.0 |
| `ed25519-dalek` | `3.0.0` | `age`: 3.0.0; `ssh`: 3.0.0; `vaelx-auth`: 3.0; `x509`: 3.0.0 | `age`: 3.0.0; `docker`: 3.0.0; `ssh`: 3.0.0; `vaelx-auth`: 3.0.0; `vaults`: 3.0.0; `x509`: 3.0.0 |
| `flate2` | `1.1.11` | `age`: 1; `keepass`: 1.1; `ospm`: 1; `ssh`: 1.1 | `age`: 1.1.11; `config`: 1.1.11; `docker`: 1.1.11; `keepass`: 1.1.11; `ospm`: 1.1.11; `ssh`: 1.1.11; `vaelx-laravel-config`: 1.1.11; `vaults`: 1.1.11 |
| `futures-core` | `0.3.34` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.34; `docker`: 0.3.34; `notification-sinks`: 0.3.34; `ospm`: 0.3.34; `ssh`: 0.3.34; `vaelx-audit`: 0.3.34; `vaelx-auth`: 0.3.34; `vaelx-laravel-config`: 0.3.34; `vaelx-laravel-dbapi`: 0.3.34; `vaelx-laravel-resilience`: 0.3.34; `vaults`: 0.3.34 |
| `futures-util` | `0.3.34` | `db`: 0.3; `docker`: 0.3 | `db`: 0.3.34; `docker`: 0.3.34; `notification-sinks`: 0.3.34; `ospm`: 0.3.34; `ssh`: 0.3.34; `vaelx-audit`: 0.3.34; `vaelx-auth`: 0.3.34; `vaelx-laravel-config`: 0.3.34; `vaelx-laravel-dbapi`: 0.3.34; `vaelx-laravel-resilience`: 0.3.34; `vaults`: 0.3.34 |
| `getrandom` | `0.4.4` | `age`: 0.4; `db`: >=0.3, <0.5; `docker`: 0.4; `exec`: 0.4; `keepass`: 0.4; `notification-sinks`: >=0.3, <0.5; `ssh`: 0.4; `vaelx-auth`: 0.4; `vaelx-laravel-resilience`: 0.4; `vaults`: 0.4, >=0.3, <0.5; `x509`: 0.4 | `age`: 0.4.4; `config`: 0.4.4; `db`: 0.2.17, 0.3.4, 0.4.4; `docker`: 0.2.17, 0.4.4; `exec`: 0.4.4; `keepass`: 0.4.4; `notification-sinks`: 0.2.17, 0.4.4; `ospm`: 0.2.17, 0.4.4; `ssh`: 0.2.17, 0.4.4; `vaelx-audit`: 0.2.17, 0.4.4; `vaelx-auth`: 0.2.17, 0.3.4, 0.4.4; `vaelx-laravel-config`: 0.2.17, 0.3.4, 0.4.4; `vaelx-laravel-dbapi`: 0.2.17, 0.3.4, 0.4.4; `vaelx-laravel-resilience`: 0.2.17, 0.3.4, 0.4.4; `vaults`: 0.2.17, 0.4.4; `x509`: 0.4.4 |
| `hex` | `0.4.3` | `notification-sinks`: 0.4; `vaelx-audit`: 0.4 | `db`: 0.4.3; `notification-sinks`: 0.4.3; `ospm`: 0.4.3; `ssh`: 0.4.3; `vaelx-audit`: 0.4.3; `vaelx-auth`: 0.4.3; `vaelx-laravel-config`: 0.4.3; `vaelx-laravel-dbapi`: 0.4.3; `vaelx-laravel-resilience`: 0.4.3; `vaults`: 0.4.3 |
| `hkdf` | `0.13.0` | `age`: 0.13.0; `vaults`: 0.13 | `age`: 0.13.0; `vaelx-auth`: 0.13.0; `vaults`: 0.13.0 |
| `hmac` | `0.13.0` | `age`: 0.13.0; `keepass`: 0.13.0; `notification-sinks`: 0.13; `ssh`: 0.13.0; `vaelx-auth`: 0.12; `vaults`: 0.13; `x509`: 0.13.0 | `age`: 0.13.0; `config`: 0.13.0; `db`: 0.13.0; `docker`: 0.13.0; `keepass`: 0.13.0; `notification-sinks`: 0.13.0; `ssh`: 0.13.0; `vaelx-audit`: 0.13.0; `vaelx-auth`: 0.12.1, 0.13.0; `vaelx-laravel-config`: 0.13.0; `vaelx-laravel-dbapi`: 0.13.0; `vaelx-laravel-resilience`: 0.13.0; `vaults`: 0.13.0; `x509`: 0.13.0 |
| `http` | `1.6.0` | `db`: 1; `docker`: 1; `notification-sinks`: 1; `retry`: 1; `vaelx-auth`: 1; `vaelx-laravel-resilience`: 1 | `db`: 1.6.0; `docker`: 1.6.0; `notification-sinks`: 1.6.0; `ospm`: 1.6.0; `retry`: 1.6.0; `ssh`: 1.6.0; `vaelx-audit`: 1.6.0; `vaelx-auth`: 1.6.0; `vaelx-laravel-config`: 1.6.0; `vaelx-laravel-dbapi`: 1.6.0; `vaelx-laravel-resilience`: 1.6.0; `vaults`: 1.6.0 |
| `http-body-util` | `0.1.5` | `db`: 0.1; `docker`: 0.1; `vaelx-auth`: 0.1 | `db`: 0.1.5; `docker`: 0.1.5; `notification-sinks`: 0.1.5; `ospm`: 0.1.5; `ssh`: 0.1.5; `vaelx-audit`: 0.1.5; `vaelx-auth`: 0.1.5; `vaelx-laravel-config`: 0.1.5; `vaelx-laravel-dbapi`: 0.1.5; `vaelx-laravel-resilience`: 0.1.5; `vaults`: 0.1.5 |
| `hyper` | `1.13.1` | `db`: 1; `docker`: 1.3 | `db`: 1.13.1; `docker`: 1.13.1; `notification-sinks`: 1.13.1; `ospm`: 1.13.1; `ssh`: 1.13.1; `vaelx-audit`: 1.13.1; `vaelx-auth`: 1.13.1; `vaelx-laravel-config`: 1.13.1; `vaelx-laravel-dbapi`: 1.13.1; `vaelx-laravel-resilience`: 1.13.1; `vaults`: 1.13.1 |
| `hyper-util` | `0.1.22` | `db`: 0.1; `docker`: 0.1.5 | `db`: 0.1.22; `docker`: 0.1.22; `notification-sinks`: 0.1.22; `ospm`: 0.1.22; `ssh`: 0.1.22; `vaelx-audit`: 0.1.22; `vaelx-auth`: 0.1.22; `vaelx-laravel-config`: 0.1.22; `vaelx-laravel-dbapi`: 0.1.22; `vaelx-laravel-resilience`: 0.1.22; `vaults`: 0.1.22 |
| `indexmap` | `2.15.0` | `db`: 2; `docker`: 2.12 | `config`: 2.15.0; `db`: 1.9.3, 2.15.0; `docker`: 2.14.2; `exec`: 2.15.0; `ospm`: 1.9.3, 2.15.0; `ssh`: 1.9.3, 2.14.2; `vaelx-audit`: 2.15.0; `vaelx-auth`: 1.9.3, 2.15.0; `vaelx-laravel-config`: 2.15.0; `vaelx-laravel-dbapi`: 2.15.0; `vaelx-laravel-resilience`: 2.15.0; `vaults`: 1.9.3, 2.15.0 |
| `laravel-rust` | `0.3.0` | `vaelx-auth`: 0.2.0; `vaelx-laravel-config`: 0.2.0; `vaelx-laravel-dbapi`: 0.2.0; `vaelx-laravel-resilience`: 0.2.0 | `vaelx-auth`: 0.2.0; `vaelx-laravel-config`: 0.2.0; `vaelx-laravel-dbapi`: 0.2.0; `vaelx-laravel-resilience`: 0.2.0 |
| `libc` | `0.2.191` | `docker`: 0.2; `vaults`: 0.2 | `age`: 0.2.191; `config`: 0.2.191; `db`: 0.2.191; `docker`: 0.2.191; `exec`: 0.2.191; `keepass`: 0.2.191; `notification-sinks`: 0.2.191; `ospm`: 0.2.191; `ssh`: 0.2.191; `vaelx-audit`: 0.2.191; `vaelx-auth`: 0.2.191; `vaelx-laravel-config`: 0.2.191; `vaelx-laravel-dbapi`: 0.2.191; `vaelx-laravel-resilience`: 0.2.191; `vaults`: 0.2.191; `x509`: 0.2.191 |
| `log` | `0.4.35` | `db`: 0.4; `docker`: 0.4 | `db`: 0.4.35; `docker`: 0.4.35; `notification-sinks`: 0.4.35; `ospm`: 0.4.35; `ssh`: 0.4.35; `vaelx-audit`: 0.4.35; `vaelx-auth`: 0.4.35; `vaelx-laravel-config`: 0.4.35; `vaelx-laravel-dbapi`: 0.4.35; `vaelx-laravel-resilience`: 0.4.35; `vaults`: 0.4.35 |
| `ml-dsa` | `0.1.3` | `ssh`: 0.1.2; `x509`: 0.1.2 | `docker`: 0.1.2; `ssh`: 0.1.2; `vaults`: 0.1.3; `x509`: 0.1.2 |
| `nix` | `0.32.0` | `exec`: 0.31.1; `ssh`: 0.32 | `docker`: 0.32.0; `exec`: 0.31.4; `ospm`: 0.31.4, 0.32.0; `ssh`: 0.32.0; `vaults`: 0.31.4 |
| `p256` | `0.14.0` | `age`: 0.14.0; `ssh`: 0.14.0; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaelx-auth`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `p384` | `0.14.0` | `ssh`: 0.14.0; `vaelx-auth`: 0.14; `x509`: 0.14.0 | `age`: 0.14.0; `docker`: 0.14.0; `ssh`: 0.14.0; `vaelx-auth`: 0.14.0; `vaults`: 0.14.0; `x509`: 0.14.0 |
| `p521` | `0.14.1` | `ssh`: 0.14.1; `x509`: 0.14.1 | `age`: 0.14.1; `docker`: 0.14.1; `ssh`: 0.14.1; `vaelx-auth`: 0.14.1; `vaults`: 0.14.1; `x509`: 0.14.1 |
| `percent-encoding` | `2.3.2` | `db`: 2; `vaults`: 2 | `db`: 2.3.2; `docker`: 2.3.2; `notification-sinks`: 2.3.2; `ospm`: 2.3.2; `ssh`: 2.3.2; `vaelx-audit`: 2.3.2; `vaelx-auth`: 2.3.2; `vaelx-laravel-config`: 2.3.2; `vaelx-laravel-dbapi`: 2.3.2; `vaelx-laravel-resilience`: 2.3.2; `vaults`: 2.3.2 |
| `regex` | `1.13.2` | `docker`: 1; `ospm`: 1 | `config`: 1.13.2; `db`: 1.13.2; `docker`: 1.13.2; `ospm`: 1.13.2; `ssh`: 1.13.2; `vaelx-audit`: 1.13.2; `vaelx-auth`: 1.13.2; `vaelx-laravel-config`: 1.13.2; `vaelx-laravel-dbapi`: 1.13.2; `vaelx-laravel-resilience`: 1.13.2; `vaults`: 1.13.2 |
| `reqwest` | `0.13.5` | `notification-sinks`: 0.13.5; `ospm`: 0.13; `vaelx-auth`: 0.12; `vaelx-laravel-resilience`: 0.13 | `notification-sinks`: 0.13.5; `ospm`: 0.13.5; `vaelx-auth`: 0.12.28, 0.13.5; `vaelx-laravel-config`: 0.13.5; `vaelx-laravel-dbapi`: 0.13.5; `vaelx-laravel-resilience`: 0.13.5 |
| `rsa` | `0.10.0` | `age`: 0.10.0; `docker`: 0.10.0; `ssh`: 0.10.0; `vaults`: 0.10; `x509`: 0.10.0 | `age`: 0.10.0; `docker`: 0.10.0; `ssh`: 0.10.0; `vaelx-auth`: 0.10.0; `vaults`: 0.10.0; `x509`: 0.10.0 |
| `rusqlite` | `0.44.0` | `db`: >=0.41, <0.45; `vaults`: >=0.41, <0.45 | `db`: 0.44.0; `vaelx-audit`: 0.44.0; `vaelx-auth`: 0.44.0; `vaelx-laravel-dbapi`: 0.44.0; `vaelx-laravel-resilience`: 0.44.0; `vaults`: 0.44.0 |
| `rustix` | `1.1.6` | `db`: 1.1.6; `docker`: 1.1.6; `exec`: 1.1.6; `ssh`: 1.1.6 | `config`: 1.1.6; `db`: 1.1.6; `docker`: 1.1.6; `exec`: 1.1.6; `keepass`: 1.1.6; `ospm`: 1.1.6; `ssh`: 1.1.6; `vaelx-audit`: 1.1.6; `vaelx-auth`: 1.1.6; `vaelx-laravel-config`: 1.1.6; `vaelx-laravel-dbapi`: 1.1.6; `vaelx-laravel-resilience`: 1.1.6; `vaults`: 1.1.6 |
| `rustls` | `0.23.49` | `db`: 0.23.46; `docker`: 0.23; `vaelx-laravel-resilience`: 0.23 | `db`: 0.23.49; `docker`: 0.23.48; `notification-sinks`: 0.23.49; `ospm`: 0.23.49; `ssh`: 0.23.48; `vaelx-audit`: 0.23.49; `vaelx-auth`: 0.23.49; `vaelx-laravel-config`: 0.23.49; `vaelx-laravel-dbapi`: 0.23.49; `vaelx-laravel-resilience`: 0.23.49; `vaults`: 0.23.49 |
| `rustls-pki-types` | `1.16.0` | `db`: 1.12, 1.9; `docker`: 1.7 | `db`: 1.16.0; `docker`: 1.16.0; `notification-sinks`: 1.16.0; `ospm`: 1.16.0; `ssh`: 1.16.0; `vaelx-audit`: 1.16.0; `vaelx-auth`: 1.16.0; `vaelx-laravel-config`: 1.16.0; `vaelx-laravel-dbapi`: 1.16.0; `vaelx-laravel-resilience`: 1.16.0; `vaults`: 1.16.0 |
| `saphyr-parser` | `0.4.1` | `config`: 0.0.12; `docker`: 0.4.1 | `config`: 0.0.12; `docker`: 0.4.1; `vaelx-laravel-config`: 0.0.12 |
| `serde` | `1.0.230` | `config`: 1.0; `db`: 1; `docker`: 1.0; `gotmpl`: 1.0; `notification-sinks`: 1; `ospm`: 1; `vaelx-audit`: 1.0; `vaelx-auth`: 1.0; `vaelx-laravel-config`: 1.0; `vaelx-laravel-dbapi`: 1.0; `vaelx-laravel-resilience`: 1.0; `vaults`: 1 | `age`: 1.0.230; `config`: 1.0.230; `db`: 1.0.230; `docker`: 1.0.230; `exec`: 1.0.230; `gotmpl`: 1.0.230; `notification-sinks`: 1.0.230; `ospm`: 1.0.230; `ssh`: 1.0.230; `vaelx-audit`: 1.0.230; `vaelx-auth`: 1.0.230; `vaelx-laravel-config`: 1.0.230; `vaelx-laravel-dbapi`: 1.0.230; `vaelx-laravel-resilience`: 1.0.230; `vaults`: 1.0.230; `x509`: 1.0.230 |
| `serde_json` | `1.0.157` | `config`: 1.0; `db`: 1.0, 1.0.157; `docker`: 1.0; `exec`: 1; `gotmpl`: 1.0; `notification-sinks`: 1.0.157; `ospm`: 1; `vaelx-audit`: 1.0; `vaelx-auth`: 1.0; `vaelx-laravel-dbapi`: 1.0; `vaelx-laravel-resilience`: 1.0; `vaults`: 1.0.157 | `config`: 1.0.157; `db`: 1.0.157; `docker`: 1.0.157; `exec`: 1.0.157; `gotmpl`: 1.0.157; `notification-sinks`: 1.0.157; `ospm`: 1.0.157; `ssh`: 1.0.157; `vaelx-audit`: 1.0.157; `vaelx-auth`: 1.0.157; `vaelx-laravel-config`: 1.0.157; `vaelx-laravel-dbapi`: 1.0.157; `vaelx-laravel-resilience`: 1.0.157; `vaults`: 1.0.157 |
| `sha1` | `0.11.0` | `keepass`: 0.11.0; `ssh`: 0.11.0; `vaelx-auth`: 0.10 | `db`: 0.6.1; `docker`: 0.11.0; `keepass`: 0.11.0; `ssh`: 0.11.0; `vaelx-auth`: 0.10.7, 0.11.0; `vaelx-laravel-config`: 0.11.0; `vaelx-laravel-dbapi`: 0.11.0; `vaelx-laravel-resilience`: 0.11.0 |
| `sha2` | `0.11.3` | `age`: 0.11; `db`: 0.11; `docker`: 0.11; `keepass`: 0.11; `notification-sinks`: 0.11; `ospm`: 0.11; `ssh`: 0.11; `vaelx-audit`: 0.11; `vaelx-auth`: 0.10; `vaelx-laravel-resilience`: 0.11; `vaults`: 0.11; `x509`: 0.11 | `age`: 0.11.3; `config`: 0.11.3; `db`: 0.10.9, 0.11.3; `docker`: 0.11.3; `keepass`: 0.11.3; `notification-sinks`: 0.11.3; `ospm`: 0.10.9, 0.11.3; `ssh`: 0.10.9, 0.11.3; `vaelx-audit`: 0.11.3; `vaelx-auth`: 0.10.9, 0.11.3; `vaelx-laravel-config`: 0.11.3; `vaelx-laravel-dbapi`: 0.11.3; `vaelx-laravel-resilience`: 0.11.3; `vaults`: 0.10.9, 0.11.3; `x509`: 0.11.3 |
| `subtle` | `2.6.1` | `age`: 2.6.1; `ssh`: 2.6.1; `vaelx-auth`: 2; `vaults`: 2; `x509`: 2.6.1 | `age`: 2.6.1; `db`: 2.6.1; `docker`: 2.6.1; `notification-sinks`: 2.6.1; `ospm`: 2.6.1; `ssh`: 2.6.1; `vaelx-audit`: 2.6.1; `vaelx-auth`: 2.6.1; `vaelx-laravel-config`: 2.6.1; `vaelx-laravel-dbapi`: 2.6.1; `vaelx-laravel-resilience`: 2.6.1; `vaults`: 2.6.1; `x509`: 2.6.1 |
| `tar` | `0.4.47` | `docker`: 0.4; `ospm`: 0.4 | `db`: 0.4.47; `docker`: 0.4.46; `ospm`: 0.4.46; `ssh`: 0.4.46; `vaelx-auth`: 0.4.47; `vaults`: 0.4.47 |
| `tempfile` | `3.27.0` | `config`: 3; `db`: 3; `docker`: 3.24; `keepass`: 3.24; `ospm`: 3; `ssh`: 3.24; `vaelx-auth`: 3.24; `vaelx-laravel-config`: 3.24; `vaelx-laravel-dbapi`: 3.24; `vaults`: 3 | `config`: 3.27.0; `db`: 3.27.0; `docker`: 3.27.0; `keepass`: 3.27.0; `ospm`: 3.27.0; `ssh`: 3.27.0; `vaelx-auth`: 3.27.0; `vaelx-laravel-config`: 3.27.0; `vaelx-laravel-dbapi`: 3.27.0; `vaelx-laravel-resilience`: 3.27.0; `vaults`: 3.27.0 |
| `testcontainers` | `0.29.2` | `db`: 0.29; `ospm`: =0.29.2; `ssh`: 0.29.2; `vaelx-auth`: 0.29; `vaults`: 0.29 | `db`: 0.29.2; `ospm`: 0.29.2; `ssh`: 0.29.2; `vaelx-auth`: 0.29.2; `vaults`: 0.29.2 |
| `thiserror` | `2.0.21` | `db`: 2; `keepass`: 2.0; `vaelx-audit`: 2 | `config`: 2.0.21; `db`: 2.0.21; `docker`: 2.0.21; `exec`: 2.0.21; `keepass`: 2.0.21; `notification-sinks`: 2.0.21; `ospm`: 2.0.21; `ssh`: 2.0.21; `vaelx-audit`: 2.0.21; `vaelx-auth`: 1.0.69, 2.0.21; `vaelx-laravel-config`: 2.0.21; `vaelx-laravel-dbapi`: 2.0.21; `vaelx-laravel-resilience`: 2.0.21; `vaults`: 2.0.21 |
| `time` | `0.3.55` | `db`: 0.2, 0.3.47; `docker`: 0.3; `keepass`: 0.3; `notification-sinks`: 0.3.47; `vaelx-audit`: 0.3; `vaelx-auth`: 0.3; `vaelx-laravel-dbapi`: 0.3; `vaults`: 0.3.47; `x509`: 0.3 | `config`: 0.3.55; `db`: 0.2.27, 0.3.55; `docker`: 0.3.55; `keepass`: 0.3.55; `notification-sinks`: 0.3.55; `ospm`: 0.3.55; `ssh`: 0.3.55; `vaelx-audit`: 0.3.55; `vaelx-auth`: 0.3.55; `vaelx-laravel-config`: 0.3.55; `vaelx-laravel-dbapi`: 0.3.55; `vaelx-laravel-resilience`: 0.3.55; `vaults`: 0.3.55; `x509`: 0.3.55 |
| `tokio` | `1.54.2` | `db`: 1.22, 1.27, 1.38; `docker`: 1.47; `notification-sinks`: 1.44; `ssh`: 1.47; `vaelx-audit`: 1.47; `vaelx-auth`: 1.47; `vaelx-laravel-config`: 1.47; `vaelx-laravel-dbapi`: 1.47; `vaelx-laravel-resilience`: 1.47 | `db`: 1.54.2; `docker`: 1.54.1; `notification-sinks`: 1.54.2; `ospm`: 1.54.2; `ssh`: 1.54.1; `vaelx-audit`: 1.54.2; `vaelx-auth`: 1.54.2; `vaelx-laravel-config`: 1.54.2; `vaelx-laravel-dbapi`: 1.54.2; `vaelx-laravel-resilience`: 1.54.2; `vaults`: 1.54.2 |
| `tokio-rustls` | `0.26.6` | `db`: 0.26; `docker`: 0.26 | `db`: 0.26.6; `docker`: 0.26.6; `notification-sinks`: 0.26.6; `ospm`: 0.26.6; `ssh`: 0.26.6; `vaelx-audit`: 0.26.6; `vaelx-auth`: 0.26.6; `vaelx-laravel-config`: 0.26.6; `vaelx-laravel-dbapi`: 0.26.6; `vaelx-laravel-resilience`: 0.26.6; `vaults`: 0.26.6 |
| `tower` | `0.5.3` | `db`: >=0.4, <0.6; `vaelx-auth`: 0.5 | `db`: 0.5.3; `notification-sinks`: 0.5.3; `ospm`: 0.5.3; `ssh`: 0.5.3; `vaelx-audit`: 0.5.3; `vaelx-auth`: 0.5.3; `vaelx-laravel-config`: 0.5.3; `vaelx-laravel-dbapi`: 0.5.3; `vaelx-laravel-resilience`: 0.5.3; `vaults`: 0.5.3 |
| `tracing` | `0.1.45` | `db`: 0.1; `notification-sinks`: 0.1; `vaelx-audit`: 0.1; `vaelx-auth`: 0.1; `vaults`: 0.1 | `db`: 0.1.45; `docker`: 0.1.44; `notification-sinks`: 0.1.45; `ospm`: 0.1.44; `ssh`: 0.1.44; `vaelx-audit`: 0.1.45; `vaelx-auth`: 0.1.45; `vaelx-laravel-config`: 0.1.44; `vaelx-laravel-dbapi`: 0.1.45; `vaelx-laravel-resilience`: 0.1.45; `vaults`: 0.1.45 |
| `tracing-subscriber` | `0.3.24` | `db`: 0.3; `docker`: 0.3; `vaelx-auth`: 0.3 | `db`: 0.3.24; `docker`: 0.3.23; `vaelx-auth`: 0.3.24; `vaelx-laravel-config`: 0.3.23; `vaelx-laravel-dbapi`: 0.3.24; `vaelx-laravel-resilience`: 0.3.24 |
| `url` | `2.5.9` | `db`: 2.5.9; `docker`: 2.5.9; `notification-sinks`: 2.5.9; `vaelx-auth`: 2.5.9; `vaelx-laravel-dbapi`: 2.5.9; `vaults`: 2.5.9 | `db`: 2.5.9; `docker`: 2.5.9; `notification-sinks`: 2.5.9; `ospm`: 2.5.9; `ssh`: 2.5.9; `vaelx-audit`: 2.5.9; `vaelx-auth`: 2.5.9; `vaelx-laravel-config`: 2.5.9; `vaelx-laravel-dbapi`: 2.5.9; `vaelx-laravel-resilience`: 2.5.9; `vaults`: 2.5.9 |
| `uuid` | `1.29.3` | `db`: 0.8, 1, 1.0; `vaelx-audit`: 1; `vaelx-auth`: 1; `vaults`: 1 | `db`: 0.8.2, 1.29.3; `vaelx-audit`: 1.29.3; `vaelx-auth`: 1.29.3; `vaelx-laravel-config`: 1.29.3; `vaelx-laravel-dbapi`: 1.29.3; `vaelx-laravel-resilience`: 1.29.3; `vaults`: 1.29.3 |
| `x25519-dalek` | `3.0.0` | `age`: 3.0.0; `ssh`: 3.0.0 | `age`: 3.0.0; `docker`: 3.0.0; `ssh`: 3.0.0; `vaults`: 3.0.0 |
| `zeroize` | `1.9.2` | `age`: 1.9.2; `db`: 1.9.2; `docker`: 1.9.2; `keepass`: 1.9.2; `notification-sinks`: 1.9.2; `ssh`: 1.9.2; `vaelx-auth`: 1.9.2; `vaults`: 1.9.2; `x509`: 1.9.2 | `age`: 1.9.2; `config`: 1.9.2; `db`: 1.9.2; `docker`: 1.9.2; `keepass`: 1.9.2; `notification-sinks`: 1.9.2; `ospm`: 1.9.2; `ssh`: 1.9.2; `vaelx-audit`: 1.9.2; `vaelx-auth`: 1.9.2; `vaelx-laravel-config`: 1.9.2; `vaelx-laravel-dbapi`: 1.9.2; `vaelx-laravel-resilience`: 1.9.2; `vaults`: 1.9.2; `x509`: 1.9.2 |
| `zip` | `9.9.0` | `docker`: 9; `ospm`: 9.9 | `docker`: 9.9.0; `ospm`: 9.9.0 |
