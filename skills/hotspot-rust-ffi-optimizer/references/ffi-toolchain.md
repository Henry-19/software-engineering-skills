# FFI Toolchain & Memory Safety Matrix

| Dynamic Language | Target FFI Binding | Marshalling Paradigm | Crate / Tooling Setup |
| :--- | :--- | :--- | :--- |
| **Python** | `pyo3` / `maturin` | Direct PyBuffer / NumPy C-API | `pyo3` (latest compatible in `Cargo.toml`, `extension-module` feature) |
| **Node.js** | `napi-rs` | ArrayBuffer / TypedArray zero-copy | `@napi-rs/cli` / `napi` crate (latest compatible) |
| **Ruby** | `rb-sys` / `magnus` | C-ABI dynamic extension | `magnus` (latest compatible in `Cargo.toml`) |
| **C / Multi-lang** | `cbindgen` | C-compatible struct layout (`#[repr(C)]`) | `libc` + standard dynamic lib (`.so`/`.dylib`/`.dll`) |

## Memory & Safety Invariants
- **Panic Boundary Safety:** Never panic across FFI boundaries; wrap entrypoints in `std::panic::catch_unwind`.
- **GIL & Thread Safety:** Release the Python GIL via `py.allow_threads(|| ...)` on pure Rust CPU loops; enforce `Send + Sync` across worker pools.
