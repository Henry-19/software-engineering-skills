---
name: deterministic-codebase-graph-navigator
description: >-
  Extracts deterministic AST-driven dependency graphs (Tree-sitter) for exact
  caller-callee/SQL lineage and Leiden community detection. Use when planning
  cross-module refactors, monolith decomposition, or dead-code/schema-impact analysis.
---

# Deterministic Codebase Graph Navigator

Maps, indexes, and navigates polyglot repositories through deterministic Abstract Syntax Tree (AST) graphs and explicit relational topology before making cross-module or schema alterations.

---

## 1. Core Operating Philosophy

1. **Topology Over Semantics ($G = (V, E)$):** Never rely on probabilistic vector embeddings or fuzzy keyword searches to verify caller-callee relationships or cross-boundary contract integrity. Code architecture is deterministic; every vertex $v \in V$ (function, class, table, route) and directed edge $e \in E$ (`calls`, `imports`, `implements`, `migrates`) must be proven by concrete AST parses.
2. **Zero Blast Radius Ignorance:** No file or function may be edited or deleted without first conducting a bidirectional topological traversal:
   $$\text{BlastRadius}(v) = \text{Ancestors}(v) \cup \text{Descendants}(v)$$
3. **Leiden Structural Modularity:** Group code modules into hierarchical community clusters using deterministic modularity optimization. Evaluate cross-boundary coupling via structural density:
   $$Q = \frac{1}{2m} \sum_{ij} \left[ A_{ij} - \frac{k_i k_j}{2m} \right] \delta(c_i, c_j)$$
4. **End-to-End Type and Lineage Fidelity:** Trace data flows continuously from the edge (HTTP route/event consumer) down through the domain layer, ORM models, and raw SQL schemas/migrations.

---

## 2. Execution Pipeline

The graph navigation workflow executes through a strict stage-gated topological pipeline:

```text
┌────────────────┐     ┌────────────────┐     ┌────────────────┐     ┌────────────────┐
│ 1. AST Parsing │ ──> │ 2. Lineage Map │ ──> │ 3. Community   │ ──> │ 4. Impact &    │
│  (Tree-sitter) │     │  Edge Creation │     │   Leiden Clust │     │   Blast Radius │
└────────────────┘     └────────────────┘     └────────────────┘     └────────────────┘
        │                                                                     │
        ▼                                                                     ▼
┌───────────────────────────────────────────────────────────────────────────────┐
│                    Stage Gate: Blast Radius Verified & Safe                    │
│           (0 Unmapped Callers, 0 Phantom References, 0 Broken DDL)            │
└───────────────────────────────────────────────────────────────────────────────┘
```

### Stage 1: Deterministic Symbol Extraction
- Parse target files using Tree-sitter AST grammar for the host language (TypeScript, Rust, Python, Go, Java, SQL).
- Identify exported symbols, declarations, interface contracts, function signatures, and database DDL table/column entities.

### Stage 2: Relational Edge Synthesis
- Construct directed multigraph edges:
  - `imports`: Direct file-level dependency.
  - `calls`: Function invocation or method dispatch.
  - `implements` / `extends`: Type-level polymorphism or interface fulfillment.
  - `queries` / `mutates`: SQL/ORM access to database schemas.
  - `routes_to`: API gateway or web framework endpoint mapping to controller handlers.

### Stage 3: Hierarchical Leiden Community Detection
- Partition the global graph into cohesive functional clusters (subsystems).
- Quantify intra-cluster density vs. inter-cluster coupling to detect leaky architectural abstractions.

### Stage 4: Topological Impact Assessment & Verification
- Prior to refactoring, run upstream depth-first search (DFS) to identify all dependent call-sites.
- Produce a deterministic diff-plan guaranteeing that interface alterations satisfy all callers without regression.

---

## 3. Domain Standards & Node/Edge Taxonomy

### 3.1 Node Entity Taxonomy ($V$)
Every entity in the codebase knowledge graph must adhere to the standardized schema:

| Entity Type | Identifier Pattern | Required Attributes |
| :--- | :--- | :--- |
| `module` | `file://<relative-path>` | `path`, `language`, `loc`, `hash` |
| `symbol` | `sym://<module-path>#<symbol-name>` | `name`, `kind` (fn/class/enum), `visibility`, `line_range` |
| `type` | `type://<module-path>#<type-name>` | `definition`, `generic_params`, `is_exported` |
| `schema` | `db://<schema>.<table-name>` | `columns`, `primary_key`, `foreign_keys`, `migration_rev` |
| `endpoint`| `http://<METHOD>:<path>` | `method`, `route`, `auth_scope`, `payload_type` |

### 3.2 Edge Relation Taxonomy ($E$)
Edges must represent verifiable syntactic or architectural bonds:

```text
(endpoint) ──[routes_to]──> (symbol:handler)
(symbol:handler) ──[calls]──> (symbol:service_method)
(symbol:service_method) ──[queries]──> (schema:table)
(symbol:impl) ──[implements]──> (type:interface)
```

> [!WARNING]
> Never assume dynamic method dispatches or magic reflections exist without flagging them as `edge_kind: dynamic_indeterminate`. Any dynamic link must be audited with static runtime asserts.

---

## 4. Git Policy

Follow `references/shared/git-policy.md`.

## 5. Production Runbook

#### Step 1: Query the Graph for Direct and Transitive Dependents
Run `scripts/get_blast_radius.py` with explicit arguments:

```bash
python scripts/get_blast_radius.py --graph <graph.json> --symbol <target_symbol_uri>
```

#### Step 2: Produce the Refactor Verification Matrix
Before touching lines of code, map schema updates, direct/transitive callers, and interface checks.

## Common Rationalizations

| Excuse | Rebuttal |
| :--- | :--- |
| "Just grep for the function name; AST is overkill." | Text search misses aliased imports, overloaded methods, and SQL-to-ORM lineage. |
| "Check only 1-hop callers." | Indirect transitive callers break silently on signature or column changes. |

## Red Flags

- Editing a shared symbol or DB column without running transitive blast-radius analysis.
- Treating dynamic reflection/dispatch as verified without `dynamic_indeterminate` flagging.

## Verification

Verify every item in `checklists/refactor-safety.md` (AST determinism, transitive caller parity, schema consistency, and clean typecheck exit 0).
