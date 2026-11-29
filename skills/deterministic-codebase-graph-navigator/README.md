# Deterministic Codebase Graph Navigator (`deterministic-codebase-graph-navigator`)

A production-grade SkillAgent operational skill engineered to convert complex, polyglot software repositories into deterministic, AST-indexed relational knowledge graphs. Inspired by AST parsing engines and Leiden modularity algorithms (such as Graphify), this skill replaces hallucination-prone vector embeddings with exact syntactic and structural dependency maps.

---

## 1. Why Deterministic Graphs Over Vector Stores?

Traditional coding agents often suffer from **structural blindness**:
- **Semantic Vector Search (RAG):** Uses cosine similarity on embedding chunks. If a function is named `cleanRecords()` but handles transactional accounting reconciliation, vector search frequently misses critical callers or confuses similar-sounding yet functionally unrelated routines.
- **Deterministic AST Graphs:** Parse code into concrete Tree-sitter abstract syntax trees. If module `A` imports symbol `B` and executes method `B.run()`, a directed edge $A \xrightarrow{\text{calls}} B$ exists with 100% mathematical certainty.

---

## 2. Capabilities

- **Polyglot AST Extraction:** Parses TypeScript, JavaScript, Python, Rust, Go, SQL DDL, and JSON/YAML configuration maps.
- **Full-Stack Lineage:** Connects HTTP endpoints directly through routing controllers, domain business logic, data access layers, down to specific database table columns.
- **Leiden Community Detection:** Partitions code into functional subsystems, identifying architectural boundary violations, cyclical dependencies, and leaky abstractions.
- **Blast Radius Computation:** Evaluates the exact set of dependent files and functions before any refactor is committed.

---

## 3. Directory Layout

```text
deterministic-codebase-graph-navigator/
├── SKILL.md                              # Mandatory agent directives and graph navigation rules
└── README.md                             # Human documentation & implementation guide
```

---

## 4. Usage Instructions

This skill is automatically activated when an agent is tasked with:
1. Large-scale structural refactoring.
2. Breaking up monoliths or microservices.
3. Database schema modifications impacting cross-module queries.
4. Tracing dead code or unused exported symbols across enterprise repositories.
