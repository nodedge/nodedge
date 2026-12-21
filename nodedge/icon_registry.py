"""Semantic icons rendered using the current Qt palette."""

from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory

from PySide6.QtCore import QByteArray, QRectF
from PySide6.QtGui import QIcon, QIconEngine, QPainter, QPalette, QPixmap
from PySide6.QtSvg import QSvgRenderer
from PySide6.QtWidgets import QApplication


@lru_cache(maxsize=None)
def _source(name: str) -> str:
    return (Path(__file__).parent / "icons" / f"{name}.svg").read_text(encoding="utf-8")


class _PaletteIconEngine(QIconEngine):
    def __init__(self, source, color=None):
        super().__init__()
        self.source = source
        self.color = color

    def clone(self):
        return _PaletteIconEngine(self.source, self.color)

    def paint(self, painter, rect, mode, state):
        palette = QApplication.palette()
        group = (
            QPalette.ColorGroup.Disabled
            if mode == QIcon.Mode.Disabled
            else QPalette.ColorGroup.Active
        )
        color = self.color or palette.color(group, QPalette.ColorRole.ButtonText).name()
        renderer = QSvgRenderer(
            QByteArray(self.source.replace("currentColor", color).encode("utf-8"))
        )
        renderer.render(painter, QRectF(rect))

    def pixmap(self, size, mode, state):
        from PySide6.QtCore import Qt

        pixmap = QPixmap(size)
        pixmap.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pixmap)
        try:
            self.paint(painter, pixmap.rect(), mode, state)
        finally:
            painter.end()
        return pixmap


class IconRegistry:
    """Resolve semantic identifiers independently of the icon provider."""

    _cache = TemporaryDirectory(prefix="nodedge-icons-")
    _catalogue = {
        "file.new": "file-plus-2",
        "file.open": "folder-open",
        "file.save": "save",
        "file.save_as": "save-all",
        "file.close_all": "copy-x",
        "file.screenshot": "camera",
        "edit.undo": "undo-2",
        "edit.redo": "redo-2",
        "edit.cut": "scissors",
        "edit.copy": "copy",
        "edit.paste": "clipboard-paste",
        "edit.delete": "trash-2",
        "edit.comment": "message-square-plus",
        "view.fit": "maximize",
        "view.tile": "panels-top-left",
        "view.toolbar": "panel-top-close",
        "view.next": "arrow-right",
        "view.previous": "arrow-left",
        "view.nodes": "blocks",
        "ui.about": "info",
        "ui.debug": "bug",
        "ui.actions": "list",
        "simulation.solver": "sliders-horizontal",
        "data.add_sheet": "sheet",
        "data.add_book": "book-plus",
        "data.remove_book": "book-minus",
        "data.remove_sheet": "file-minus",
        "data.add_plot": "chart-no-axes-combined",
        "data.variable": "variable",
        "data.edit": "pencil",
        "data.restore": "rotate-ccw",
        "block.sqrt": "radical",
        "block.power": "superscript",
        "block.square": "superscript",
        "block.gain": "x",
        "block.not_equal": "equal-not",
        "block.less": "chevron-left",
        "block.greater": "chevron-right",
        "block.positive": "plus",
        "block.negative": "minus",
        "block.units": "ruler",
        "block.add": "plus",
        "block.subtract": "minus",
        "block.multiply": "x",
        "block.true_divide": "divide",
        "block.floor_divide": "divide",
        "block.mod": "percent",
        "block.equal": "equal",
        "block.constant": "arrow-right",
        "block.output": "arrow-left",
        "block.python": "code",
        "block.integral": "sigma",
        "block.discrete_transfer_function": "activity",
        "block.maths": "calculator",
        "block.advanced_maths": "square-function",
        "block.logics": "equal",
        "block.custom": "activity",
        "node.status.ready": "circle-check",
        "node.status.invalid": "circle-alert",
        "node.status.dirty": "clock",
        "ui.close_window": "x",
        "ui.login": "log-in",
        "ui.search_property": "search",
        "ui.alarm": "bell",
        "ui.questions": "circle-help",
        "ui.settings": "settings",
        "ui.home_page": "house",
        "ui.flow_chart": "git-branch",
        "ui.line_chart": "chart-line",
        "ui.menu": "menu",
        "ui.chevron_left": "chevron-left",
        "ui.create": "plus",
        "ui.restore": "copy",
        "simulation.start": "play",
        "simulation.stop": "square",
        "simulation.pause": "pause",
        "simulation.realtime": "alarm-clock-check",
    }

    @classmethod
    def icon(cls, identifier: str, color=None) -> QIcon:
        name = cls._catalogue[identifier]
        source = _source(name)
        return QIcon(_PaletteIconEngine(source, color))

    @classmethod
    def stylesheet_path(cls, identifier: str) -> str:
        """Materialize a palette-colored SVG for Qt stylesheet URLs."""
        name = cls._catalogue[identifier]
        color = QApplication.palette().color(QPalette.ColorRole.ButtonText).name()
        target = Path(cls._cache.name) / f"{name}-{color[1:]}.svg"
        if not target.exists():
            source = _source(name)
            target.write_text(source.replace("currentColor", color), encoding="utf-8")
        return target.as_posix()

    @classmethod
    def for_block(cls, block_class) -> QIcon:
        """Share operation selection between the node tree and context menu."""
        module = block_class.__module__.rsplit(".", 1)[-1]
        operation = block_class.evalString or module.removesuffix("_block")
        return cls.block_icon(operation, block_class.libraryTitle)

    @classmethod
    def block_icon(cls, operation: str, category: str) -> QIcon:
        """Resolve operation-specific icons, falling back to a category icon."""
        identifier = f"block.{operation}"
        if identifier not in cls._catalogue:
            identifier = f"block.{category}"
        if identifier not in cls._catalogue:
            identifier = "block.custom"
        return cls.icon(identifier)
