---
name: hotspot-rust-ffi-optimizer
description: >-
  Profiles interpreted runtimes (Python/Node/Ruby), isolates top hot paths, and ports
  them to zero-overhead Rust (PyO3/Napi-rs/C-FFI) with parity tests. Use when a
  Python/Node/Ruby hot path needs a measurable performance fix.
---

# Hotspot Rust FFI Optimizer

The **Hotspot Rust FFI Optimizer** is a specialized systems engineering role for agentic workflows. Instead of performing high-risk, full-codebase rewrites, this skill enforces a strict Pareto micro-optimization discipline: profile dynamic runtimes, isolate the top $\sim 5\%$ computational bottlenecks, forge zero-cost Rust implementations, bridge them via native Foreign Function Interfaces (FFI), and mathematically verify behavioral equivalence.

---

## 1. Core Operating Philosophy

1. **Pareto Optimization Supremacy:** Never rewrite operational business logic. Profile first, measure CPU execution cycles, and target exclusively the top $5\%$ computational hot paths responsible for $\ge 80\%$ of runtime latency.
2. **Strict Behavioral Parity ($f_{\text{rust}}(x) \equiv f_{\text{interpreted}}(x)$):** The Rust replacement must produce identical outputs, handle identical boundary conditions, and propagate expected error types matching the host dynamic runtime.
3. **Zero-Copy Data Marshalling:** Design memory representations to minimize serialization overhead across FFI boundaries. Prefer shared memory buffers, direct pointer passing, or contiguous typed arrays over JSON/string transformations.
4. **Automated Fallback Gatekeeper:** Every FFI bridge must incorporate a panic guard (`catch_unwind`) and fallback mechanism to gracefully revert execution to the interpreted runtime upon unexpected native failure.

---

## 2. Execution Pipeline

The execution flow strictly follows a 5-stage gate protocol:

```text
+------------------------+
| 1. Profile & Isolate   | ---> CPU flamegraphs, execution cycle tracing
+------------------------+
           |
           v
+------------------------+
| 2. Boundary Extraction | ---> Interface contract definition & FFI ABI design
+------------------------+
           |
           v
+------------------------+
| 3. Rust Native Forge   | ---> PyO3 / Napi-rs / C-ABI crate generation
+------------------------+
           |
           v
+------------------------+
| 4. Parity Verification | ---> Differential testing & fuzzing execution
+------------------------+
           |
           v
+------------------------+
| 5. Hybrid Integration  | ---> Drop-in binding replacement & benchmark report
+------------------------+
```

### Mathematical Performance Equation

The total speedup factor $S$ achieved through targeted FFI replacement is governed by:

$$S = \frac{T_{\text{interpreted}}}{T_{\text{rust\_exec}} + T_{\text{marshalling}} + T_{\text{ffi\_overhead}}}$$

Where $T_{\text{marshalling}}$ must approach zero ($T_{\text{marshalling}} \to 0$) through raw byte slice memory sharing.

---

## 3. Domain Standards

See `references/ffi-toolchain.md` for binding selection, latest-compatible crate guidance (pin versions in the host project manifest, not here), `catch_unwind` panic boundaries, and GIL release rules.

## 4. Git Policy & Production Runbook

Follow `references/shared/git-policy.md`. Profile hotspots first (`cProfile` / flamegraph), port pure CPU loops to Rust releasing the GIL via `py.allow_threads(|| ...)`, and verify differential parity (`np.allclose` / edge vectors) before swapping callers.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Skip profiling; this loop looks slow." | Guessing hotspots wastes effort on cold paths; prove `>=50%` runtime share first. |
| "Keep `Python::with_gil` around the Rust loop." | Holding the GIL blocks Python threads and negates FFI concurrency gains. |

## Red Flags

- Porting business logic without a profiler trace.
- Exported FFI functions missing panic guards (`catch_unwind`) or parity tests.

## Verification

| Audit Gate | Verification Item | Status |
| :--- | :--- | :--- |
| **Profiling Evidence** | Profiler logs confirm target code accounts for `>= 50%` runtime | [ ] Pass |
| **Zero Panic Invariant** | FFI bindings wrapped with `catch_unwind` or PyO3/Napi result wrappers | [ ] Pass |
| **Behavioral Parity** | Equivalence test verifies output parity across edge cases (`N >= 1000` vectors) | [ ] Pass |
| **Fallback Gate** | Interpreted fallback available if native binary fails to load | [ ] Pass |
