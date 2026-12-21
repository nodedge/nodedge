import logging

from PySide6.QtCore import QEvent, Signal
from PySide6.QtGui import QEnterEvent, QMouseEvent
from PySide6.QtWidgets import QMenu, QMenuBar

from nodedge.icon_registry import IconRegistry

logger = logging.getLogger(__name__)


class HomeMenu(QMenu):
    pressed = Signal()

    def __init__(self, parent):
        super(HomeMenu, self).__init__(parent)
        self.setIcon(IconRegistry.icon("ui.home_page"))
        self._hovered = False

    def mousePressEvent(self, event: QMouseEvent) -> None:
        self.pressed.emit()
        super(HomeMenu, self).mousePressEvent(event)

    def enterEvent(self, event: QEnterEvent) -> None:
        self._hovered = True
        super(HomeMenu, self).enterEvent(event)

    def leaveEvent(self, event: QEvent) -> None:
        self._hovered = False
        super(HomeMenu, self).leaveEvent(event)


class MenuBar(QMenuBar):
    def __init__(self, parent):
        super(MenuBar, self).__init__(parent)

        self.homeMenu = HomeMenu(self)
        self.homeMenu.setTitle("&Home")

        menuAction = self.addMenu(self.homeMenu)

        menuAction.toggled.connect(self.onHomeMenuActionTriggered)

    def onHomeMenuActionTriggered(self):
        self.homeMenu.pressed.emit()

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if "Home" in self.actionAt(event.pos()).text():
            self.homeMenu.pressed.emit()

        logger.debug("Menu bar pressed.")
        super(MenuBar, self).mousePressEvent(event)
