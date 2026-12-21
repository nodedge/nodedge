"""Functional graph state, independent of graphics and execution engines.

Only structural integrity is enforced here. Scientific type compatibility,
cardinality and execution-specific cycle policies belong to graph validation.
"""

from dataclasses import dataclass, field
from enum import Enum
from types import MappingProxyType
from typing import Any, Mapping
from uuid import uuid4


def _new_id() -> str:
    return str(uuid4())


class PortDirection(str, Enum):
    INPUT = "input"
    OUTPUT = "output"


@dataclass(frozen=True)
class PortInstance:
    """An instance endpoint; descriptor_id identifies its component port."""

    descriptor_id: str
    direction: PortDirection
    id: str = field(default_factory=_new_id)
    type_id: str = "any"
    allow_multiple: bool = False

    def __post_init__(self) -> None:
        # Accept the public string values but reject ambiguous direction values.
        object.__setattr__(self, "direction", PortDirection(self.direction))


@dataclass(frozen=True)
class NodeInstance:
    """Component configuration, without layout, evaluation cache or widgets."""

    descriptor_id: str
    id: str = field(default_factory=_new_id)
    title: str = ""
    ports: tuple[PortInstance, ...] = ()
    parameters: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(self, "ports", tuple(self.ports))


@dataclass(frozen=True)
class Connection:
    """Directed link between two port instance IDs."""

    source_port_id: str
    target_port_id: str
    id: str = field(default_factory=_new_id)


class GraphModel:
    """Own graph topology and keep endpoint references consistent.

    IDs are opaque nonempty strings, unique across nodes, ports and connections.
    Replacement keeps instance IDs and cannot silently remove connected ports.
    Cycles are representable for future simulation/workflow policies.
    """

    def __init__(self) -> None:
        self._nodes: dict[str, NodeInstance] = {}
        self._ports: dict[str, PortInstance] = {}
        self._connections: dict[str, Connection] = {}

    @property
    def nodes(self) -> Mapping[str, NodeInstance]:
        return MappingProxyType(self._nodes)

    @property
    def ports(self) -> Mapping[str, PortInstance]:
        return MappingProxyType(self._ports)

    @property
    def connections(self) -> Mapping[str, Connection]:
        return MappingProxyType(self._connections)

    def _check_ids(self, node: NodeInstance, replacing: bool = False) -> None:
        ids = [node.id, *(port.id for port in node.ports)]
        if any(not isinstance(value, str) or not value for value in ids):
            raise ValueError("Instance IDs must be nonempty strings")
        if len(set(ids)) != len(ids):
            raise ValueError("Node and port instance IDs must be unique")
        occupied = set(self._nodes) | set(self._ports) | set(self._connections)
        if replacing:
            old = self._nodes[node.id]
            occupied.difference_update([old.id, *(port.id for port in old.ports)])
        duplicates = occupied.intersection(ids)
        if duplicates:
            raise ValueError(f"Instance IDs already exist: {sorted(duplicates)}")

    def add_node(self, node: NodeInstance) -> None:
        self._check_ids(node)
        self._nodes[node.id] = node
        self._ports.update((port.id, port) for port in node.ports)

    def replace_node(self, node: NodeInstance) -> None:
        """Update configuration while retaining node identity and valid links."""
        self._check_ids(node, replacing=True)
        ports = {port.id: port for port in node.ports}
        old_ports = {port.id for port in self._nodes[node.id].ports}
        for connection in self._connections.values():
            for port_id in (connection.source_port_id, connection.target_port_id):
                if port_id in old_ports and ports.get(port_id) != self._ports[port_id]:
                    raise ValueError(f"Disconnect port {port_id!r} before changing it")
        for port_id in old_ports:
            del self._ports[port_id]
        self._nodes[node.id] = node
        self._ports.update(ports)

    def add_connection(self, connection: Connection) -> None:
        if not isinstance(connection.id, str) or not connection.id:
            raise ValueError("Connection ID must be a nonempty string")
        if (
            connection.id in self._nodes
            or connection.id in self._ports
            or connection.id in self._connections
        ):
            raise ValueError(f"Instance ID already exists: {connection.id!r}")
        for port_id in (connection.source_port_id, connection.target_port_id):
            if port_id not in self._ports:
                raise ValueError(f"Unknown port instance: {port_id!r}")
        source = self._ports[connection.source_port_id]
        target = self._ports[connection.target_port_id]
        if (
            source.direction != PortDirection.OUTPUT
            or target.direction != PortDirection.INPUT
        ):
            raise ValueError("Connect an output port to an input port")
        self._connections[connection.id] = connection

    def remove_connection(self, connection_id: str) -> None:
        del self._connections[connection_id]

    def remove_node(self, node_id: str) -> None:
        """Remove a node and its incident links as one topology operation."""
        node = self._nodes.pop(node_id)
        port_ids = {port.id for port in node.ports}
        for connection in tuple(self._connections.values()):
            if port_ids.intersection(
                (connection.source_port_id, connection.target_port_id)
            ):
                del self._connections[connection.id]
        for port_id in port_ids:
            del self._ports[port_id]
