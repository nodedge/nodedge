from types import SimpleNamespace

from nodedge.blocks.block import Block
from nodedge.edge import Edge
from nodedge.graph_adapter import graph_from_scene
from nodedge.node import Node
from nodedge.scene import Scene
from nodedge.socket_type import SocketType


def test_scene_snapshot_keeps_topology_and_is_independent(qtbot):
    scene = Scene()
    source = Block(scene)
    source.params = [SimpleNamespace(name="value", value=[2])]
    target = Node(scene, inputSocketTypes=[SocketType.Any])
    edge = Edge(scene, target.inputSockets[0], source.outputSockets[0])
    Edge(scene, source.outputSockets[0])  # In-progress drag is not a connection.
    graph = graph_from_scene(scene)
    assert len(graph.nodes) == 2
    assert len(graph.connections) == 1
    connection = graph.connections[f"legacy:edge:{edge.id}"]
    assert connection.source_port_id == f"legacy:port:{source.outputSockets[0].id}"
    assert connection.target_port_id == f"legacy:port:{target.inputSockets[0].id}"
    node = graph.nodes[f"legacy:node:{source.id}"]
    assert node.descriptor_id == "legacy:operation:0"
    source.params[0].value.append(3)
    source.title = "changed"
    source.pos = (100, 200)
    assert node.parameters == {"value": [2]}
    assert node.title != source.title
    assert graph_from_scene(scene).nodes[node.id].ports == node.ports
    scene.clear()
    assert len(graph.nodes) == 2


def test_snapshot_matches_scene_serialization_round_trip(qtbot):
    scene = Scene()
    scene.simulator.config.finalTime = 1.0
    first = Node(scene, "source", outputSocketTypes=[SocketType.Any])
    second = Node(scene, "target", inputSocketTypes=[SocketType.Any])
    Edge(scene, first.outputSockets[0], second.inputSockets[0])
    before = graph_from_scene(scene)
    restored = Scene()
    assert restored.deserialize(scene.serialize())
    after = graph_from_scene(restored)
    assert before.nodes == after.nodes
    assert before.connections == after.connections
    scene.clear()
    restored.clear()
