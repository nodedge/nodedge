import pytest
from PySide6.QtCore import QSize

from nodedge.icon_registry import IconRegistry


@pytest.mark.parametrize("identifier", sorted(IconRegistry._catalogue))
def test_registered_icon_renders(qapp, identifier):
    icon = IconRegistry.icon(identifier)
    assert not icon.isNull()
    image = icon.pixmap(QSize(24, 24)).toImage()
    assert any(image.pixelColor(x, y).alpha() for x in range(24) for y in range(24))


def test_unknown_icon():
    with pytest.raises(KeyError):
        IconRegistry.icon("unknown")


def test_stylesheet_icon(qapp):
    from pathlib import Path

    path = Path(IconRegistry.stylesheet_path("ui.close_window"))
    assert path.is_file()
    assert "currentColor" not in path.read_text(encoding="utf-8")


def test_catalogue_provenance():
    from pathlib import Path
    import nodedge

    folder = Path(nodedge.__file__).parent / "icons"
    icons = set(folder.glob("*.svg"))
    assert {path.stem for path in icons} == set(IconRegistry._catalogue.values())
    for path in icons:
        assert path.read_text(encoding="utf-8").startswith(
            "<!-- @license lucide-static v0.468.0 - ISC -->"
        )


def test_palette_switch_recolors_existing_icons(qapp):
    from pathlib import Path
    from nodedge.application_styler import ApplicationStyler

    palette, stylesheet = qapp.palette(), qapp.styleSheet()
    icon = IconRegistry.icon("block.add")
    try:
        for theme, expected in (("Light", "#1b1c22"), ("Dark", "#ffffff")):
            styler = ApplicationStyler(theme)
            styler.setFontSize("14")
            image = icon.pixmap(24, 24).toImage()
            assert image.pixelColor(12, 12).name() == expected
            svg = Path(IconRegistry.stylesheet_path("ui.close_window"))
            assert expected in svg.read_text(encoding="utf-8")
            assert svg.as_posix() in qapp.styleSheet()
    finally:
        qapp.setPalette(palette)
        qapp.setStyleSheet(stylesheet)


def test_matching_tree_and_menu_icons(qtbot):
    from PySide6.QtCore import Qt
    from nodedge.blocks.block_config import BLOCKS
    from nodedge.mdi_widget import MdiWidget
    from nodedge.node_tree_widget import NodeTreeWidget

    tree, editor = NodeTreeWidget(), MdiWidget()
    qtbot.addWidget(tree)
    qtbot.addWidget(editor)
    codes = set()
    for i in range(tree.topLevelItemCount()):
        group = tree.topLevelItem(i)
        for j in range(group.childCount()):
            item = group.child(j)
            code = item.data(0, Qt.UserRole + 1)
            codes.add(code)
            menu_icon = editor.nodeActions[code].icon()
            assert not menu_icon.isNull()
            assert item.icon(0).pixmap(32).toImage() == menu_icon.pixmap(32).toImage()
    assert codes == set(BLOCKS) and codes


@pytest.mark.parametrize(
    "operation,category,expected",
    [
        ("add", "maths", "block.add"),
        ("sin", "advanced_maths", "block.advanced_maths"),
        ("unknown", "unknown", "block.custom"),
    ],
)
def test_operation_fallback(qapp, operation, category, expected):
    icon = IconRegistry.block_icon(operation, category)
    assert icon.pixmap(32).toImage() == IconRegistry.icon(expected).pixmap(32).toImage()
