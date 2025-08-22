from qgis.PyQt.QtWidgets import QAction, QMessageBox

class CriticalityPlugin:
    def __init__(self, iface):
        self.iface = iface
        self.action = None

    def initGui(self):
        self.action = QAction("Criticality Plugin", self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.iface.addToolBarIcon(self.action)
        self.iface.addPluginToMenu("&Criticality Plugin", self.action)

    def unload(self):
        self.iface.removeToolBarIcon(self.action)
        self.iface.removePluginMenu("&Criticality Plugin", self.action)

    def run(self):
        QMessageBox.information(self.iface.mainWindow(), "Criticality Plugin", "Hello! Your plugin is working.")
