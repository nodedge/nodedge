"""Domain tests require neither a QApplication nor editor modules."""

from dataclasses import replace
import subprocess
import sys

import pytest

from nodedge.core import (
    Connection,
    GraphModel,
    NodeInstance,
    PortDirection,
    PortInstance,
)


@pytest.fixture
def graph_pair():
    graph = GraphModel()
    source = PortInstance("value", PortDirection.OUTPUT)
    target = PortInstance("value", PortDirection.INPUT)
    left = NodeInstance("example.constant", ports=(source,), parameters={"value": 2})
    right = NodeInstance("example.display", ports=(target,))
    graph.add_node(left)
    graph.add_node(right)
    return graph, left, right, source, target


def test_core_imports_when_qt_is_unavailable():
    script = """
import importlib.abc
import sys
class NoQt(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.startswith(('PySide', 'PyQt', 'qtpy')):
            raise ImportError('Qt deliberately unavailable')
sys.meta_path.insert(0, NoQt())
from nodedge.core import GraphModel, NodeInstance
graph = GraphModel()
graph.add_node(NodeInstance('example.constant'))
assert len(graph.nodes) == 1
assert 'nodedge.scene' not in sys.modules
"""
    subprocess.run([sys.executable, "-S", "-c", script], check=True)


def test_instance_and_descriptor_identity_are_separate():
    first = NodeInstance("example.constant")
    second = NodeInstance("example.constant")
    assert first.id != second.id
    assert first.descriptor_id == second.descriptor_id


def test_edit_preserves_identity_and_connection(graph_pair):
    graph, left, right, source, target = graph_pair
    connection = Connection(source.id, target.id)
    graph.add_connection(connection)
    graph.replace_node(replace(left, title="renamed", parameters={"value": 3}))
    assert graph.nodes[left.id].parameters == {"value": 3}
    assert graph.connections[connection.id] == connection
    with pytest.raises(ValueError, match="Disconnect port"):
        graph.replace_node(replace(left, ports=()))
    assert graph.nodes[left.id].ports == (source,)


def test_removing_node_removes_only_incident_connections(graph_pair):
    graph, left, right, source, target = graph_pair
    graph.add_connection(Connection(source.id, target.id))
    graph.remove_node(left.id)
    assert list(graph.nodes) == [right.id]
    assert list(graph.ports) == [target.id]
    assert not graph.connections


def test_duplicate_ids_fail_without_partial_changes(graph_pair):
    graph, left, right, source, target = graph_pair
    for node in (
        left,
        NodeInstance("other", ports=(source,)),
        NodeInstance("other", id=target.id),
    ):
        with pytest.raises(ValueError, match="already exist"):
            graph.add_node(node)
    with pytest.raises(ValueError, match="unique"):
        graph.add_node(NodeInstance("other", ports=(source, source)))
    assert len(graph.nodes) == 2
    assert len(graph.ports) == 2


def test_invalid_endpoints_are_rejected(graph_pair):
    graph, left, right, source, target = graph_pair
    with pytest.raises(ValueError, match="Unknown port"):
        graph.add_connection(Connection(source.id, "missing"))
    with pytest.raises(ValueError, match="output port to an input"):
        graph.add_connection(Connection(target.id, source.id))
    graph.add_connection(Connection(source.id, target.id, id="link"))
    with pytest.raises(ValueError, match="already exists"):
        graph.add_connection(Connection(source.id, target.id, id="link"))
    graph.remove_connection("link")
    assert not graph.connections


def test_topology_is_read_only(graph_pair):
    graph, left, *_ = graph_pair
    with pytest.raises(TypeError):
        graph.nodes[left.id] = left


@pytest.mark.parametrize("bad_id", ["", None, 42])
def test_invalid_instance_id(bad_id):
    with pytest.raises(ValueError, match="nonempty strings"):
        GraphModel().add_node(NodeInstance("example", id=bad_id))
