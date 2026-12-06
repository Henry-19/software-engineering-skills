"""Extract transitive upstream callers for a target symbol in a codebase AST graph."""

import argparse
import json
from pathlib import Path


def get_blast_radius(graph_file: Path, target_symbol: str) -> list[str]:
    with graph_file.open(encoding="utf-8") as f:
        graph = json.load(f)
    adj: dict[str, list[str]] = {}
    for edge in graph.get("edges", []):
        if edge.get("relation") in ("calls", "queries", "imports"):
            adj.setdefault(edge["target"], []).append(edge["source"])
    visited, stack, dependents = {target_symbol}, [target_symbol], []
    while stack:
        curr = stack.pop()
        for src in adj.get(curr, []):
            if src not in visited:
                visited.add(src)
                dependents.append(src)
                stack.append(src)
    return dependents


def main() -> None:
    parser = argparse.ArgumentParser(description="Compute transitive blast radius from AST graph.")
    parser.add_argument("--graph", required=True, type=Path, help="Path to graph JSON file")
    parser.add_argument("--symbol", required=True, help="Target symbol URI")
    args = parser.parse_args()
    deps = get_blast_radius(args.graph, args.symbol)
    print(json.dumps({"target": args.symbol, "dependents": deps, "count": len(deps)}, indent=2))


if __name__ == "__main__":
    main()
