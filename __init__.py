def classFactory(iface):  # Required by QGIS
    from .CriticalityPlugin import CriticalityPlugin
    return CriticalityPlugin(iface)
