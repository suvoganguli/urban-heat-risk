from pathlib import Path

# ============================================================
# PROJECT ROOT AND DIRECTORIES
# ============================================================

ROOT = Path(__file__).resolve().parent

DATA_DIR = ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"

OUTPUTS_DIR = ROOT / "outputs"
FIGURES_DIR = OUTPUTS_DIR / "figures"
TABLES_DIR = OUTPUTS_DIR / "tables"

NOTEBOOKS_DIR = ROOT / "notebooks"

# Create directories automatically
for p in [
    DATA_DIR,
    RAW_DIR,
    PROCESSED_DIR,
    OUTPUTS_DIR,
    FIGURES_DIR,
    TABLES_DIR,
    NOTEBOOKS_DIR,
]:
    p.mkdir(parents=True, exist_ok=True)

# ============================================================
# STUDY AREA SETTINGS
# ============================================================

CITY_NAME = "Hyderabad"
PROJECT_NAME = "urban-heat-risk"

BBOX = {
    "lon_min": 78.25,
    "lat_min": 17.25,
    "lon_max": 78.67,
    "lat_max": 17.55,
}

CRS_GEO = "EPSG:4326"
CRS_PROJECTED = "EPSG:3857"

GRID_SIZE_METERS = 1000

# ============================================================
# GENERAL PIPELINE SETTINGS
# ============================================================

SAVE_FIGURES = True
SAVE_INTERMEDIATE = True
OVERWRITE_OUTPUTS = True

EPSILON = 1e-3
FIG_DPI = 300

# Optional clipping / normalization settings
CLIP_NORMALIZED_TO_UNIT_INTERVAL = True
USE_LOG_TRANSFORM_FOR_SKEWED_FEATURES = True

# ============================================================
# RAW DATA FOLDERS
# ============================================================

BOUNDARIES_RAW_DIR = RAW_DIR / "boundaries"
LST_RAW_DIR = RAW_DIR / "landsat_lst"
WORLDPOP_RAW_DIR = RAW_DIR / "worldpop"
SENTINEL2_RAW_DIR = RAW_DIR / "sentinel2"
WORLDCOVER_RAW_DIR = RAW_DIR / "worldcover"
OPEN_BUILDINGS_RAW_DIR = RAW_DIR / "open_buildings"
ECONOMIC_RAW_DIR = RAW_DIR / "economic_proxy"
NIGHTLIGHTS_RAW_DIR = RAW_DIR / "nightlights"

for p in [
    BOUNDARIES_RAW_DIR,
    LST_RAW_DIR,
    WORLDPOP_RAW_DIR,
    SENTINEL2_RAW_DIR,
    WORLDCOVER_RAW_DIR,
    OPEN_BUILDINGS_RAW_DIR,
    ECONOMIC_RAW_DIR,
    NIGHTLIGHTS_RAW_DIR,
]:
    p.mkdir(parents=True, exist_ok=True)

# ============================================================
# CORE PROCESSED FILES
# ============================================================

BOUNDARY_FILE = PROCESSED_DIR / "hyderabad_boundary.geojson"
GRID_FILE = PROCESSED_DIR / "hyderabad_grid_1km.parquet"

GRID_LST_FILE = PROCESSED_DIR / "hyderabad_grid_lst.parquet"
GRID_POP_FILE = PROCESSED_DIR / "hyderabad_grid_pop.parquet"
GRID_ENV_FILE = PROCESSED_DIR / "hyderabad_grid_environment.parquet"
GRID_BUILDINGS_FILE = PROCESSED_DIR / "hyderabad_grid_buildings.parquet"
GRID_ECON_FILE = PROCESSED_DIR / "hyderabad_grid_economic.parquet"

FINAL_FEATURES_FILE = PROCESSED_DIR / "hyderabad_heat_features.parquet"
FINAL_INDICES_FILE = PROCESSED_DIR / "hyderabad_heat_indices.parquet"

FINAL_FEATURES_GEOJSON = PROCESSED_DIR / "hyderabad_heat_features.geojson"
FINAL_INDICES_GEOJSON = PROCESSED_DIR / "hyderabad_heat_indices.geojson"

HOTSPOTS_TABLE_FILE = TABLES_DIR / "top_hotspots.csv"
SUMMARY_STATS_FILE = TABLES_DIR / "grid_summary_stats.csv"

# ============================================================
# FIGURE FILES
# ============================================================

FIG_BOUNDARY = FIGURES_DIR / "01_boundary.png"
FIG_GRID = FIGURES_DIR / "02_grid.png"
FIG_LST = FIGURES_DIR / "03_lst_day_mean.png"
FIG_POP = FIGURES_DIR / "04_population_density.png"
FIG_NDVI = FIGURES_DIR / "05_ndvi_mean.png"
FIG_IMPERVIOUS = FIGURES_DIR / "06_impervious_ratio.png"
FIG_BUILDING_DENSITY = FIGURES_DIR / "07_building_density.png"
FIG_CROWDING = FIGURES_DIR / "08_crowding_index.png"
FIG_ADAPTIVE_CAPACITY = FIGURES_DIR / "09_adaptive_capacity_proxy.png"

FIG_HEI = FIGURES_DIR / "10_heat_exposure_index.png"
FIG_CDI = FIGURES_DIR / "11_cooling_deficit_index.png"
FIG_ADI = FIGURES_DIR / "12_adaptive_deficit_index.png"
FIG_HRS = FIGURES_DIR / "13_heat_risk_score.png"
FIG_HOTSPOTS = FIGURES_DIR / "14_top_hotspots.png"

# ============================================================
# LOCKED RAW FEATURE COLUMNS
# ============================================================

GRID_ID_COL = "grid_id"
GEOMETRY_COL = "geometry"

RAW_FEATURE_COLUMNS = [
    "lst_day_mean",
    "pop_density",
    "ndvi_mean",
    "impervious_ratio",
    "building_density",
    "building_area_fraction",
    "crowding_index",
    "adaptive_capacity_proxy",
]

# You may not always have building_area_fraction separately in the
# final exported table, but it is useful to define here because
# crowding_index can depend on it.

FINAL_EXPORT_COLUMNS = [
    GRID_ID_COL,
    "lst_day_mean",
    "pop_density",
    "ndvi_mean",
    "impervious_ratio",
    "building_density",
    "crowding_index",
    "adaptive_capacity_proxy",
    "HEI",
    "CDI",
    "ADI",
    "HRS",
    GEOMETRY_COL,
]

# ============================================================
# LOCKED INDEX NAMES
# ============================================================

HEI_COL = "HEI"
CDI_COL = "CDI"
ADI_COL = "ADI"
HRS_COL = "HRS"

# ============================================================
# LOCKED WEIGHTS
# ============================================================

WEIGHTS = {
    "HEI_lst": 0.5,
    "HEI_pop": 0.5,
    "CDI_ndvi_inverse": 0.5,
    "CDI_impervious": 0.5,
    "ADI_crowding": 0.4,
    "ADI_building_density": 0.2,
    "ADI_adaptive_capacity_inverse": 0.4,
    "HRS_hei": 0.4,
    "HRS_cdi": 0.3,
    "HRS_adi": 0.3,
}

# ============================================================
# FEATURE GROUPS
# ============================================================

HEAT_FEATURES = ["lst_day_mean"]
POPULATION_FEATURES = ["pop_density"]
ENVIRONMENT_FEATURES = ["ndvi_mean", "impervious_ratio"]
BUILDING_FEATURES = ["building_density", "building_area_fraction", "crowding_index"]
ECONOMIC_FEATURES = ["adaptive_capacity_proxy"]

SKEWED_FEATURES_FOR_LOG = [
    "pop_density",
    "building_density",
    "crowding_index",
]

NORMALIZE_FEATURES = [
    "lst_day_mean",
    "pop_density",
    "ndvi_mean",
    "impervious_ratio",
    "building_density",
    "crowding_index",
    "adaptive_capacity_proxy",
]

# ============================================================
# NOTEBOOK INPUT / OUTPUT REFERENCE
# ============================================================

NOTEBOOK_IO = {
    "01_setup": {
        "outputs": [BOUNDARY_FILE, GRID_FILE, FIG_BOUNDARY, FIG_GRID],
    },
    "02_heat": {
        "inputs": [GRID_FILE],
        "outputs": [GRID_LST_FILE, FIG_LST],
    },
    "03_population": {
        "inputs": [GRID_FILE],
        "outputs": [GRID_POP_FILE, FIG_POP],
    },
    "04_environment": {
        "inputs": [GRID_FILE],
        "outputs": [GRID_ENV_FILE, FIG_NDVI, FIG_IMPERVIOUS],
    },
    "05_buildings": {
        "inputs": [GRID_FILE],
        "outputs": [GRID_BUILDINGS_FILE, FIG_BUILDING_DENSITY, FIG_CROWDING],
    },
    "06_economic": {
        "inputs": [GRID_FILE],
        "outputs": [GRID_ECON_FILE, FIG_ADAPTIVE_CAPACITY],
    },
    "07_final": {
        "inputs": [
            GRID_LST_FILE,
            GRID_POP_FILE,
            GRID_ENV_FILE,
            GRID_BUILDINGS_FILE,
            GRID_ECON_FILE,
        ],
        "outputs": [
            FINAL_FEATURES_FILE,
            FINAL_INDICES_FILE,
            FINAL_FEATURES_GEOJSON,
            FINAL_INDICES_GEOJSON,
            HOTSPOTS_TABLE_FILE,
            SUMMARY_STATS_FILE,
            FIG_HEI,
            FIG_CDI,
            FIG_ADI,
            FIG_HRS,
            FIG_HOTSPOTS,
        ],
    },
}

# ============================================================
# LOCKED FORMULAS (TEXT ONLY, FOR DOCUMENTATION / REFERENCE)
# ============================================================

FORMULAS = {
    "crowding_index_preferred": (
        "crowding_index = pop_density / (building_area_fraction + EPSILON)"
    ),
    "crowding_index_fallback": (
        "crowding_index = pop_density / (building_density + EPSILON)"
    ),
    "adaptive_capacity_proxy_fallback": (
        "adaptive_capacity_proxy = 1 - ("
        "0.4 * crowding_index_norm + "
        "0.3 * impervious_ratio_norm + "
        "0.3 * (1 - ndvi_mean_norm)"
        ")"
    ),
    "HEI": (
        "HEI = 0.5 * lst_day_mean_norm + 0.5 * pop_density_norm"
    ),
    "CDI": (
        "CDI = 0.5 * (1 - ndvi_mean_norm) + 0.5 * impervious_ratio_norm"
    ),
    "ADI": (
        "ADI = 0.4 * crowding_index_norm + "
        "0.2 * building_density_norm + "
        "0.4 * (1 - adaptive_capacity_proxy_norm)"
    ),
    "HRS": (
        "HRS = 0.4 * HEI + 0.3 * CDI + 0.3 * ADI"
    ),
}

# ============================================================
# HELPER LABELS FOR MAPS / REPORTING
# ============================================================

PLOT_LABELS = {
    "lst_day_mean": "Daytime Land Surface Temperature",
    "pop_density": "Population Density",
    "ndvi_mean": "Mean NDVI",
    "impervious_ratio": "Impervious Surface Ratio",
    "building_density": "Building Density",
    "crowding_index": "Crowding Index",
    "adaptive_capacity_proxy": "Adaptive Capacity Proxy",
    "HEI": "Heat Exposure Index",
    "CDI": "Cooling Deficit Index",
    "ADI": "Adaptive Deficit Index",
    "HRS": "Heat Risk Score",
}

# ============================================================
# OPTIONAL HELPER FUNCTIONS
# ============================================================

def ensure_parent_dir(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def get_bbox_tuple():
    return (
        BBOX["lon_min"],
        BBOX["lat_min"],
        BBOX["lon_max"],
        BBOX["lat_max"],
    )


def print_config_summary():
    print("Project:", PROJECT_NAME)
    print("City:", CITY_NAME)
    print("BBOX:", BBOX)
    print("CRS_GEO:", CRS_GEO)
    print("CRS_PROJECTED:", CRS_PROJECTED)
    print("Grid size (m):", GRID_SIZE_METERS)
    print("Processed dir:", PROCESSED_DIR)
    print("Figures dir:", FIGURES_DIR)

def save_figure(fig, path, dpi=None):
    if dpi is None:
        dpi = FIG_DPI

    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    print(f"Saved figure to: {path}")
