from PySide6.QtWidgets import QPushButton, QSizePolicy

from nodedge.icon_registry import IconRegistry


class HeaderIconButton(QPushButton):
    def __init__(self, parent=None, iconId=None, text=None):
        super().__init__(parent)
        # self.setFlat(True)
        # self.setCheckable(True)
        self.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.setFixedWidth(40)
        self.setFixedHeight(40)
        self.text = text

        if text is not None:
            text = text.lower()
            text = text.replace(" ", "")
            self.setObjectName(f"{text}Button")

        self.defaultIcon = IconRegistry.icon(iconId)
        self.setIcon(self.defaultIcon)


class HeaderTextButton(QPushButton):
    def __init__(self, parent=None, text=None):
        super().__init__(parent)
        self.text = text
        self.setText(self.text)
        self.setCheckable(True)

        if text is not None:
            text = text.lower()
            text = text.replace(" ", "")
            self.setObjectName(f"{text}Button")


class HeaderMenuIconButton(HeaderIconButton):
    def __init__(self, parent=None, iconId=None, text=None, toggleIconId=None):
        super().__init__(parent, iconId, text)
        self.setCheckable(True)
        self.setFlat(True)
        self.toggled.connect(self.onToggled)

        self.toggleIcon = IconRegistry.icon(toggleIconId)

    def onToggled(self, checked):
        self.setIcon(self.toggleIcon if checked else self.defaultIcon)
