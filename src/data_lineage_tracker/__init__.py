"""Initializes the data lineage tracker package."""

from .core.lineage_analyzer import LineageAnalyzer
from .models import LineageGraph, LineageNode
from .config import Config

__all__ = [
    'LineageAnalyzer',
    'LineageGraph',
    'LineageNode',
    'Config'
]

def main():
    """Example usage of the data lineage tracker package."""
    config = Config()
    analyzer = LineageAnalyzer(config)
    graph = LineageGraph()
    node1 = LineageNode(name='node1', dependencies=[])
    node2 = LineageNode(name='node2', dependencies=[node1])
    graph.add_node(node1)
    graph.add_node(node2)
    analyzer.analyze(graph)

if __name__ == '__main__':
    main()
