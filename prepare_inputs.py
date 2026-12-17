"""Download the public reference rasters required by the Trà Leng workflow."""
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
BASE = "https://raw.githubusercontent.com/ThinhNgo96/TerraGuard3D/main"

FILES = {
    "data/terrain/outputs/dem_tra_leng_utm48n.tif": "nguoi_1_dia_hinh_3d/outputs/dem_tra_leng_utm48n.tif",
    "data/terrain/outputs/slope_deg_utm48n.tif": "nguoi_1_dia_hinh_3d/outputs/slope_deg_utm48n.tif",
    "data/terrain/outputs/slope_score_utm48n.tif": "nguoi_1_dia_hinh_3d/outputs/slope_score_utm48n.tif",
    "data/rainfall/outputs/rain_score_2020_10_26_28_molave_utm48n.tif": "nguoi_3_mua_sat_lo/outputs/rain_score_2020_10_26_28_molave_utm48n.tif",
    "data/rainfall/outputs/rain_score_2020_10_22_24_it_mua_utm48n.tif": "nguoi_3_mua_sat_lo/outputs/rain_score_2020_10_22_24_it_mua_utm48n.tif",
}

def main():
    for relative_path, source_path in FILES.items():
        destination = ROOT / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        if destination.exists() and destination.stat().st_size > 0:
            print(f"[SKIP] {relative_path}")
            continue
        url = f"{BASE}/{source_path}"
        print(f"[GET] {url}")
        with urlopen(url, timeout=60) as response:
            data = response.read()
        if not data:
            raise RuntimeError(f"Empty response for {url}")
        destination.write_bytes(data)
        print(f"[OK] {relative_path}: {len(data):,} bytes")

if __name__ == "__main__":
    main()
