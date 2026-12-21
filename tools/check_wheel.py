"""Smoke-test an installed distribution from outside the source tree."""

from importlib.metadata import distribution
from pathlib import Path
import sys

from PySide6.QtWidgets import QApplication

from nodedge.application_styler import ApplicationStyler
from nodedge.blocks.autogen.maths.add_block import NumpyAddBlock
from nodedge.icon_registry import IconRegistry
from nodedge.nodedge_app_window import NodedgeAppWindow


def main():
    dist = distribution("nodedge")
    assert (
        Path(dist.locate_file("nodedge"))
        .resolve()
        .is_relative_to(Path(sys.prefix).resolve())
    )
    entry = next(
        e
        for e in dist.entry_points
        if e.group == "console_scripts" and e.name == "nodedge"
    )
    assert callable(entry.load())

    # PySide reports slot exceptions via excepthook and may still exit with 0.
    failures = []

    def capture_exception(kind, error, traceback):
        failures.append(error)
        sys.__excepthook__(kind, error, traceback)

    sys.excepthook = capture_exception
    app = QApplication([])
    window = NodedgeAppWindow()
    window.mainWidget.setSlideTransition(False)
    window.resize(1280, 800)
    window.show()
    editor = window.mdiWindow
    menu = window.homepageWindow.mainWidget.mainBodyFrame.leftMenuWidget
    menu.anim.setCurrentTime(menu.anim.duration())
    assert all(not button.icon().isNull() for button in menu.buttons.values())
    editor.pythonConsoleDock.hide()
    subwindow = editor.newFile()
    subwindow.showMaximized()
    scene = subwindow.widget().scene
    blocks = []
    for i, status in enumerate(("ready", "dirty", "invalid")):
        node = NumpyAddBlock(scene)
        node.pos = (-100, -140 + i * 110)
        node.isDirty = status != "ready"
        node.isInvalid = status == "invalid"
        blocks.append(node)
    scene.isModified = False
    editor.nodesTreeWidget.expandAll()
    styler = ApplicationStyler()
    for theme in ("Dark", "Light"):
        styler.setCustomPalette(theme)
        assert app.styleSheet() and 'url("icon:' not in app.styleSheet()
        for identifier in IconRegistry._catalogue:
            image = IconRegistry.icon(identifier).pixmap(24, 24).toImage()
            assert any(
                image.pixelColor(x, y).alpha() for x in range(24) for y in range(24)
            ), identifier
        for toolbar in (editor.fileToolBar, editor.editToolBar, editor.simuToolbar):
            for action in toolbar.actions():
                assert action.isSeparator() or not action.icon().isNull(), action.text()
        for name, page in (
            ("home", window.homepageWindow),
            ("editor", editor),
            ("dats", window.datsWindow),
        ):
            window.mainWidget.setCurrentWidget(page)
            app.processEvents()
            if page is editor:
                subwindow.widget().graphicsView.centerOn(0, 0)
                app.processEvents()
            assert window.mainWidget.currentIndex() == window.mainWidget.indexOf(page)
            assert window.grab().save(f"{name}-{theme}.png")
    assert [node.graphicsNode.statusLabel.toolTip() for node in blocks] == [
        "Ready",
        "Dirty",
        "Invalid",
    ]
    window.close()
    assert not failures, failures
    print("Installed entry point, themes, icons and workspace rendering verified")


if __name__ == "__main__":
    main()
