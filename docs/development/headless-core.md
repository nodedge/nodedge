# Headless graph core (M1)

The first increment for [#6](https://github.com/ludodo23/nodedge/issues/6)
introduces `nodedge.core`. It uses only the Python standard library and does
not import Qt, create widgets or evaluate blocks.

```python
from nodedge.core import (
    Connection, GraphModel, NodeInstance, PortDirection, PortInstance,
)

output = PortInstance("value", PortDirection.OUTPUT)
input_port = PortInstance("value", PortDirection.INPUT)
source = NodeInstance("example.constant", ports=(output,), parameters={"value": 2})
target = NodeInstance("example.display", ports=(input_port,))
graph = GraphModel()
graph.add_node(source)
graph.add_node(target)
graph.add_connection(Connection(output.id, input_port.id))
```

Node and port instance IDs are opaque strings generated with UUID4 by default.
Descriptor IDs identify the component or its named port, independently of
instance identity. Callers restoring a model can supply instance IDs explicitly.
`dataclasses.replace` can update a node's title or parameters while retaining
identity. `replace_node` rejects changes to connected ports; disconnect first.
Removing a node removes its incident connections. Topology mappings are read-only;
parameter values remain application-owned configuration data.

The graph enforces ID uniqueness, existing endpoints and output-to-input links.
Scientific types (#8), cardinality and execution-specific cycle policies (#9)
are pending. Cyclic graphs can therefore be represented. Port `type_id` is an
opaque reference, not an implemented scientific type system.

## Legacy editor bridge

```python
from nodedge.graph_adapter import graph_from_scene

graph = graph_from_scene(scene)
```

The bridge copies nodes, ports, parameter values and completed connections from
an existing Qt `Scene`. It normalizes links drawn from input to output and omits
unfinished dragged edges. It raises `ValueError` for structurally invalid links.
Layout, dirty flags, evaluation caches and graphics objects are not copied.
Editing a scene after capture does not update the snapshot. Capturing a scene
still requires the Qt editor; constructing a `GraphModel` directly does not.

The editor remains authoritative: Node/Block/Scene, undo/redo, code generation
and simulation still use the inherited implementation. Replacing that ownership
and connecting GUI commands to the core are further steps in #6. No legacy file
format or ID policy is changed. The bridge prefixes existing numeric IDs with
`legacy:node:`, `legacy:port:` and `legacy:edge:`; legacy ID reuse/copy behavior
has not yet been replaced by #7. Descriptor references use legacy operation
codes (or class names for plain nodes) pending the plugin descriptor registry.

Versioned serialization (#10), legacy migration (#11) and headless execution
(#12) remain pending. A graph snapshot is not a runnable simulation.

## Verification

Run `pdm run test tests/core_graph_test.py tests/graph_adapter_test.py`.
The core import test starts a clean Python subprocess with site packages
disabled and Qt imports explicitly blocked. Bridge tests exercise real Qt
scenes and a round trip through the existing scene serializer with a configured
simulation end time and distinct node titles. Run `pdm run test` for GUI
regressions.
