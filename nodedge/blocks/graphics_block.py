"""Graphics representation of a simulation block."""
from nodedge.graphics_node import GraphicsNode
from nodedge.icon_registry import IconRegistry


class GraphicsBlock(GraphicsNode):
    def initSizes(self):
        super().initSizes()
        self.width = 200
        self.height = 80
        self.edgeRoundness = 2.0
        self.edgePadding = 0.0
        self.titleHorizontalPadding = 8.0
        self.titleVerticalPadding = 18.0

    def initStyle(self):
        super().initStyle()
        self._displayed_status = None
        self.status_icons = {
            "ready": IconRegistry.icon("node.status.ready", "#229954"),
            "dirty": IconRegistry.icon("node.status.dirty", "#b7791f"),
            "invalid": IconRegistry.icon("node.status.invalid", "#d64545"),
        }

    def paint(self, painter, QStyleOptionGraphicsItem, widget=None):
        super().paint(painter, QStyleOptionGraphicsItem, widget)
        status = "ready"
        if self.node.isDirty:
            status = "dirty"
        if self.node.isInvalid:
            status = "invalid"
        if status != self._displayed_status:
            self.statusLabel.setPixmap(self.status_icons[status].pixmap(20, 20))
            self.statusLabel.setToolTip(status.capitalize())
            self._displayed_status = status
