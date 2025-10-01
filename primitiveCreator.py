try:
    from PySide2 import QtCore, QtGui, QtWidgets
    from shiboken2 import wrapInstance
except:
    from PySide6 import QtCore, QtGui, QtWidgets
    from shiboken6 import wrapInstance

import maya.OpenMayaUI as omui
import maya.cmds as cmds
import os

ICON_PATH = r"C:/Users/thamm/OneDrive/Documents/maya/2024/scripts/objectCreator-main/icons"

class PrimitiveCreatorDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.resize(300, 350)
        self.setWindowTitle('Primitive Creator')

        self._main_layout = QtWidgets.QVBoxLayout(self)

        self._primitive_listWidget = QtWidgets.QListWidget()
        self._primitive_listWidget.setIconSize(QtCore.QSize(60, 60))
        self._primitive_listWidget.setViewMode(QtWidgets.QListView.IconMode)
        self._primitive_listWidget.setSelectionMode(QtWidgets.QListView.SingleSelection)
        self._primitive_listWidget.setResizeMode(QtWidgets.QListView.Adjust)
        self._main_layout.addWidget(self._primitive_listWidget)

        self._name_layout = QtWidgets.QHBoxLayout()
        self._main_layout.addLayout(self._name_layout)
        self._name_label = QtWidgets.QLabel('Name:')
        self._name_lineEdit = QtWidgets.QLineEdit()
        self._name_layout.addWidget(self._name_label)
        self._name_layout.addWidget(self._name_lineEdit)

        self._button_layout = QtWidgets.QHBoxLayout()
        self._main_layout.addLayout(self._button_layout)
        self._create_button = QtWidgets.QPushButton('Create')
        self._cancel_button = QtWidgets.QPushButton('Cancel')
        self._button_layout.addWidget(self._create_button)
        self._button_layout.addWidget(self._cancel_button)

        self._create_button.clicked.connect(self._createPrimitive)
        self._cancel_button.clicked.connect(self.close)

        self._initIconWidgets()

    def _initIconWidgets(self):
        prims = ['cone', 'cube', 'sphere', 'torus']
        for prim in prims:
            icon_file = os.path.join(ICON_PATH, f"{prim}.png")
            item = QtWidgets.QListWidgetItem(prim)
            if os.path.exists(icon_file):
                item.setIcon(QtGui.QIcon(icon_file))
            self._primitive_listWidget.addItem(item)

    def _createPrimitive(self):
        item = self._primitive_listWidget.currentItem()
        if not item:
            cmds.warning("Please select a primitive.")
            return

        prim = item.text()
        name = self._name_lineEdit.text() or prim

        if prim == "cube":
            cmds.polyCube(name=name)
        elif prim == "sphere":
            cmds.polySphere(name=name)
        elif prim == "cone":
            cmds.polyCone(name=name)
        elif prim == "torus":
            cmds.polyTorus(name=name)

def run():
    global ui
    try:
        ui.close()
    except:
        pass

    ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
    ui = PrimitiveCreatorDialog(parent=ptr)
    ui.show()

if __name__ == "__main__":
    run()