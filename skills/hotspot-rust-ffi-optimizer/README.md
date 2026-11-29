# Hotspot Rust FFI Optimizer (`hotspot-rust-ffi-optimizer`)

## Overview

The **Hotspot Rust FFI Optimizer** is a production-grade skill designed for Antigravity and AI Agent frameworks. It provides actionable execution patterns for profiling interpreted codebases (Python, Node.js, Ruby), isolating high-friction computational hotspots, and writing zero-overhead Rust FFI extensions using standard binding frameworks (`pyo3`, `napi-rs`, `rb-sys`).

Instead of attempting full system rewrites—which introduce high architectural risk and regressions—this skill focuses on targeting the critical $5\%$ of functions responsible for latency bottlenecks.

## Directory Structure

```text
hotspot-rust-ffi-optimizer/
├── SKILL.md                              # Main agent operational rules & workflow guidelines
└── README.md                             # Human documentation & technical manual
```

## Key Capabilities

1. **Hotspot Profiling Strategy:** Guidelines for identifying execution latency via CPU sampling, flamegraphs, and runtime tracing tools.
2. **FFI Binding Generation:** Standardized templates for PyO3 (Python), Napi-rs (Node.js/TypeScript), and Magnus/rb-sys (Ruby).
3. **Behavioral Equivalence Verification:** Automated differential testing to mathematically guarantee identical output parity ($f_{\text{rust}}(x) \equiv f_{\text{interpreted}}(x)$).
4. **Zero-Copy Memory Architecture:** Patterns for leveraging raw pointers, typed buffers, and contiguous arrays to eliminate FFI serialization penalties.

## Provenance

- **Source Reference:** Inspired by high-performance micro-optimization practices and lightweight FFI migration tooling (`EL4CTEO/fast-anything`).
- **Category:** `02-software-engineering/systems-and-backend`
- **Target Environments:** Antigravity Agent, Claude Code, Cursor, Windsurf, Copilot Workspace.

## Usage

Agents should activate this skill whenever tasked with:
- Optimizing slow Python, Node.js, or Ruby backend functions.
- Performing targeted micro-benchmarking and performance profiling.
- Writing PyO3 or Napi-rs bindings for existing interpreted applications.
- Reducing cloud infrastructure computing costs by accelerating execution bottlenecks.
