import os
import sys
from pathlib import Path

# Ubuntu packages QGIS Processing as a system plugin, outside Python's default path.
for plugin_path in ("/usr/share/qgis/python", "/usr/share/qgis/python/plugins"):
    if plugin_path not in sys.path:
        sys.path.append(plugin_path)

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from qgis.core import QgsApplication, QgsProject, QgsProcessingModelAlgorithm
from processing.core.Processing import Processing

root = Path(__file__).resolve().parents[1]
project_path = root / "dia_chat_mo_hinh" / "outputs" / "mo_hinh_mcda_qgis.qgs"

app = QgsApplication([], False)
app.initQgis()
Processing.initialize()
try:
    project = QgsProject.instance()
    if not project.read(str(project_path)):
        raise RuntimeError(f"QGIS could not read project: {project_path}")
    layers = list(project.mapLayers().values())
    if not layers:
        raise RuntimeError("QGIS project loaded but contains no layers")
    invalid = [layer.name() for layer in layers if not layer.isValid()]
    if invalid:
        raise RuntimeError("Invalid QGIS project layers: " + ", ".join(invalid))
    model_path = root / "dia_chat_mo_hinh" / "outputs" / "landslide_mcda_3layers.model3"
    model = QgsProcessingModelAlgorithm()
    if not model.fromFile(str(model_path)):
        raise RuntimeError(f"QGIS could not parse Processing model: {model_path}")
    if not model.validate():
        raise RuntimeError("QGIS loaded the Processing model but validation failed")
    print(f"PASS: QGIS loaded project ({len(layers)} valid layers) and validated the 3-factor Processing model.")
finally:
    app.exitQgis()
