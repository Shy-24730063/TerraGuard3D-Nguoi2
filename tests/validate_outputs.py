from pathlib import Path
import json
import xml.etree.ElementTree as ET

import geopandas as gpd
import numpy as np
import rasterio

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dia_chat_mo_hinh" / "outputs"
TERRAIN = ROOT / "data" / "terrain" / "outputs"
RAIN = ROOT / "data" / "rainfall" / "outputs"

EXPECTED = [
    "lithology_tra_leng.gpkg",
    "lithology_score_utm48n.tif",
    "mock_rain_score_utm48n.tif",
    "lsi_mock_test_utm48n.tif",
    "lsi_mock_test_map.png",
    "lsi_molave_2020_10_26_28_utm48n.tif",
    "lsi_dry_2020_10_22_24_utm48n.tif",
    "lsi_so_sanh_2_ky_map.png",
    "landslide_mcda_3layers.model3",
    "mo_hinh_mcda_qgis.qgs",
    "metadata.json",
]

for name in EXPECTED:
    path = OUT / name
    assert path.exists() and path.stat().st_size > 0, f"Missing/empty output: {path}"

meta = json.loads((OUT / "metadata.json").read_text(encoding="utf-8"))
assert meta["crs"] in ("EPSG:32648", "32648")
assert meta["width"] == 382 and meta["height"] == 375
assert meta["factor_weights"] == {"slope": 0.4, "lithology": 0.3, "rain": 0.3}
assert "SIMULATED_FROM_DEM_AND_SLOPE" in meta["lithology_data_status"]

reference_path = TERRAIN / "dem_tra_leng_utm48n.tif"
with rasterio.open(reference_path) as ref:
    ref_signature = (ref.crs, ref.width, ref.height, ref.transform)
    assert ref.width == 382 and ref.height == 375
    assert ref.crs.to_epsg() == 32648
    assert abs(ref.transform.a) == 30 and abs(ref.transform.e) == 30
for folder in (TERRAIN, RAIN, OUT):
    for path in folder.glob("*.tif"):
        with rasterio.open(path) as ds:
            signature = (ds.crs, ds.width, ds.height, ds.transform)
            assert signature == ref_signature, f"Grid mismatch: {path}"

for name in ("lithology_score_utm48n.tif", "mock_rain_score_utm48n.tif"):
    with rasterio.open(OUT / name) as ds:
        arr = ds.read(1)
        valid = arr[ds.read_masks(1) > 0]
        assert valid.size and valid.min() >= 1 and valid.max() <= 5, name

for name in ("lsi_mock_test_utm48n.tif", "lsi_molave_2020_10_26_28_utm48n.tif", "lsi_dry_2020_10_22_24_utm48n.tif"):
    with rasterio.open(OUT / name) as ds:
        arr = ds.read(1)
        valid = arr[np.isfinite(arr)]
        assert valid.size and valid.min() >= 1.0 and valid.max() <= 5.0, name

gdf = gpd.read_file(OUT / "lithology_tra_leng.gpkg")
assert len(gdf) > 0 and gdf.geometry.notna().all()
assert "data_status" in gdf.columns
assert set(gdf["data_status"]) == {"SIMULATED_FROM_DEM_AND_SLOPE"}

qgs_path = OUT / "mo_hinh_mcda_qgis.qgs"
qgs_root = ET.parse(qgs_path).getroot()
datasources = [e.text for e in qgs_root.findall(".//projectlayers/maplayer/datasource")]
assert len(datasources) >= 10, f"QGIS project should contain the full source/output layer stack; found {len(datasources)}"
assert any("../../data/terrain/outputs/dem_tra_leng_utm48n.tif" in x for x in datasources)
assert any("../../data/rainfall/outputs/rain_score_2020_10_26_28_molave_utm48n.tif" in x for x in datasources)
assert not any("Người 1" in x or "Người 2" in x or "Người 3" in x for x in datasources)
for source in datasources:
    resolved = (OUT / source).resolve()
    assert resolved.exists(), f"Broken QGIS project source: {source} -> {resolved}"

model_root = ET.parse(OUT / "landslide_mcda_3layers.model3").getroot()
model_text = ET.tostring(model_root, encoding="unicode")
for required in ("slope_score", "lithology_score", "rain_score", "gdal:rastercalculator", "A*0.4 + B*0.3 + C*0.3"):
    assert required in model_text, f"Missing model element: {required}"

print("PASS: output files, raster grids, value ranges, GeoPackage, QGIS sources and model XML.")
