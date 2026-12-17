import os
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from qgis.core import QgsApplication, QgsProject

root = Path(__file__).resolve().parents[1]
project_path = root / "dia_chat_mo_hinh" / "outputs" / "mo_hinh_mcda_qgis.qgs"

app = QgsApplication([], False)
app.initQgis()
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
    print(f"PASS: QGIS loaded project and {len(layers)} layers are valid.")
finally:
    app.exitQgis()
