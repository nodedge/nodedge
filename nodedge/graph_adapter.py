"""One-way compatibility bridge from the Qt editor to the headless domain.

Snapshots never evaluate blocks or retain references to editor objects. The
editor remains authoritative until its command/history layer is migrated.
"""

from copy import deepcopy
from typing import TYPE_CHECKING

from nodedge.core import (
    Connection,
    GraphModel,
    NodeInstance,
    PortDirection,
    PortInstance,
)

if TYPE_CHECKING:
    from nodedge.scene import Scene


def graph_from_scene(scene: "Scene") -> GraphModel:
    """Copy functional configuration; omit layout and unfinished dragged edges.

    Legacy numeric IDs are namespaced, not regenerated. Their persistence rules
    still apply; this bridge does not migrate legacy files to a new schema.
    """
    graph = GraphModel()
    for node in scene.nodes:
        ports = tuple(
            PortInstance(
                id=f"legacy:port:{socket.id}",
                descriptor_id=f"{direction.value}:{socket.index}",
                direction=direction,
                type_id=f"legacy:socket-type:{socket.socketType.value}",
                allow_multiple=socket.allowMultiEdges,
            )
            for direction, sockets in (
                (PortDirection.INPUT, node.inputSockets),
                (PortDirection.OUTPUT, node.outputSockets),
            )
            for socket in sockets
        )
        operation_code = getattr(node, "operationCode", None)
        descriptor_id = (
            f"legacy:operation:{operation_code}"
            if operation_code is not None
            else f"legacy:class:{type(node).__module__}.{type(node).__qualname__}"
        )
        graph.add_node(
            NodeInstance(
                id=f"legacy:node:{node.id}",
                descriptor_id=descriptor_id,
                title=node.title,
                ports=ports,
                parameters={
                    param.name: deepcopy(param.value)
                    for param in getattr(node, "params", ())
                },
            )
        )
    for edge in scene.edges:
        source, target = edge.sourceSocket, edge.targetSocket
        if source is None or target is None:
            continue
        # The editor allows drawing a connection starting from either end.
        if source.isInput and target.isOutput:
            source, target = target, source
        graph.add_connection(
            Connection(
                id=f"legacy:edge:{edge.id}",
                source_port_id=f"legacy:port:{source.id}",
                target_port_id=f"legacy:port:{target.id}",
            )
        )
    return graph
