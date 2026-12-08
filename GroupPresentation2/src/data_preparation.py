"""Section C - data loading, cleaning and integration (owner: Antonio).

Rebuilds the Group 5 Ontario property dataset used in Workshop C and turns it into a
model-ready, all-numeric dataframe for the classification models.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.neighbors import BallTree

TORONTO_DOWNTOWN = (43.6532, -79.3832)
KITCHENER_DOWNTOWN = (43.4516, -80.4925)
ONTARIO_LAT_RANGE = (41.6, 56.9)
ONTARIO_LNG_RANGE = (-95.2, -74.3)
MIN_VALID_PRICE = 10_000
CITY_SIZE_ORDER = ["Small (<10k)", "Medium (10k-100k)", "Large (100k-500k)", "Very large (500k+)"]


def load_properties(path):
    """Read the Kaggle listings file and give the columns clear snake_case names."""
    listings = pd.read_csv(path, index_col=0)
    return listings.rename(columns={"Address": "address", "AreaName": "area_name",
                                    "Price ($)": "price", "lat": "lat", "lng": "lng"})


def clean_properties(listings):
    """Apply the Group 5 cleaning rules and report how many rows each rule removes."""
    rules = {
        "missing coordinates (-999)": (listings["lat"] != -999) & (listings["lng"] != -999),
        "coordinates outside Ontario": listings["lat"].between(*ONTARIO_LAT_RANGE)
                                       & listings["lng"].between(*ONTARIO_LNG_RANGE),
        f"price under ${MIN_VALID_PRICE:,}": listings["price"] >= MIN_VALID_PRICE,
        "duplicated listing (same address and price)": ~listings.duplicated(["address", "price"]),
    }
    keep = pd.Series(True, index=listings.index)
    for rule_name, rule_mask in rules.items():
        removed = (keep & ~rule_mask).sum()
        print(f"Removed {removed:>5,} rows: {rule_name}")
        keep &= rule_mask
    cleaned = listings[keep].copy()
    print(f"Rows kept: {len(cleaned):,} of {len(listings):,}")
    return cleaned


def haversine_km(lat, lng, point):
    """Great-circle distance in km from each (lat, lng) to a fixed (lat, lng) point."""
    lat1, lng1 = np.radians(lat), np.radians(lng)
    lat2, lng2 = np.radians(point[0]), np.radians(point[1])
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lng2 - lng1) / 2) ** 2
    return 6371.0 * 2 * np.arcsin(np.sqrt(a))


def build_name_lookup(census):
    """Map lower-case municipality names (and their English part before ' / ') to census codes."""
    lookup = {}
    for code_value, name in zip(census["csd_code"], census["csd_name"]):
        for variant in {name, name.split(" / ")[0]}:
            lookup.setdefault(variant.lower(), []).append(code_value)
    return lookup


def match_municipality(address, lookup, population):
    """Return the census code whose name matches the end of the address (longest match, largest population)."""
    words = address.replace(", ON", "").replace(",ON", "").split()
    for size in range(min(5, len(words)), 0, -1):
        candidate = " ".join(words[-size:]).lower()
        if candidate in lookup:
            return max(lookup[candidate], key=lambda c: population.get(c, 0))
    return np.nan


def fill_by_nearest_neighbour(listings, column):
    """Give unmatched listings the value of their nearest matched listing (haversine on lat/lng)."""
    matched = listings[listings[column].notna()]
    unmatched = listings[listings[column].isna()]
    if len(unmatched):
        tree = BallTree(np.radians(matched[["lat", "lng"]].values), metric="haversine")
        _, nearest = tree.query(np.radians(unmatched[["lat", "lng"]].values), k=1)
        listings.loc[unmatched.index, column] = matched[column].values[nearest[:, 0]]
    return listings


def assign_region(division_code):
    """Group Statistics Canada census divisions into eight Ontario regions."""
    if division_code == 3520:
        return "toronto"
    if division_code in (3518, 3519, 3521, 3524):
        return "gta_excl_toronto"
    if division_code == 3530:
        return "waterloo_region"
    if division_code in (3522, 3523, 3525, 3526, 3528, 3529):
        return "golden_horseshoe_other"
    if 3531 <= division_code <= 3542:
        return "southwestern"
    if division_code <= 3514 or division_code == 3547:
        return "eastern"
    if division_code in (3515, 3516, 3543, 3544, 3546):
        return "central"
    return "northern"


def size_class(population):
    """Ordered size band of the municipality, based on its 2021 population."""
    if population < 10_000:
        return CITY_SIZE_ORDER[0]
    if population < 100_000:
        return CITY_SIZE_ORDER[1]
    if population < 500_000:
        return CITY_SIZE_ORDER[2]
    return CITY_SIZE_ORDER[3]


def build_study_dataset(data_dir):
    """Clean the listings and join census indicators, inception dates and location features."""
    data_dir = Path(data_dir)
    listings_raw = load_properties(data_dir / "properties.csv")
    census = pd.read_csv(data_dir / "census_2021_csd_ontario.csv")
    inception_dates = pd.read_csv(data_dir / "municipality_inception_dates.csv")
    print(f"Listings: {listings_raw.shape} | Census municipalities: {census.shape} | "
          f"Inception dates: {inception_dates.shape}\n")

    listings = clean_properties(listings_raw)

    population_by_code = dict(zip(census["csd_code"], census["population_2021"]))
    name_lookup = build_name_lookup(census)
    listings["csd_code"] = listings["address"].apply(match_municipality,
                                                     args=(name_lookup, population_by_code))
    print(f"\nMatched to a municipality by address: {listings['csd_code'].notna().mean():.1%} "
          "(the rest take their nearest matched neighbour)")
    listings = fill_by_nearest_neighbour(listings, "csd_code")
    listings["csd_code"] = listings["csd_code"].astype(int)

    census_columns = [c for c in census.columns if c not in ("csd_code", "csd_name")]
    census[census_columns] = census[census_columns].fillna(census[census_columns].median())

    study = (listings
             .merge(census, on="csd_code", how="left")
             .merge(inception_dates[["csd_code", "municipality_inception_date"]], on="csd_code", how="left")
             .rename(columns={"csd_name": "municipality"}))
    study["is_condo_unit"] = study["address"].str.strip().str.startswith("#").astype(int)
    study["distance_to_toronto_km"] = haversine_km(study["lat"], study["lng"], TORONTO_DOWNTOWN)
    study["distance_to_kitchener_km"] = haversine_km(study["lat"], study["lng"], KITCHENER_DOWNTOWN)
    study["region"] = (study["csd_code"] // 1000).apply(assign_region)
    study["city_size_class"] = study["population_2021"].apply(size_class)
    return study


def build_model_dataset(study):
    """Turn the study dataset into an all-numeric modelling table (same steps as Workshop C, Sections E-G)."""
    df = study.copy()
    df["city_size_code"] = pd.Categorical(df["city_size_class"], categories=CITY_SIZE_ORDER,
                                          ordered=True).codes
    dates = pd.to_datetime(df["municipality_inception_date"], errors="coerce")
    df["inception_date_missing"] = dates.isna().astype(int)
    julian = dates.apply(lambda d: d.to_julian_date() if pd.notna(d) else np.nan)
    df["municipality_inception_julian"] = julian.fillna(julian.median())

    region_dummies = pd.get_dummies(df["region"], prefix="region", drop_first=True, dtype=int)
    drop = ["address", "area_name", "csd_code", "municipality", "region",
            "city_size_class", "municipality_inception_date"]
    model_df = pd.concat([df.drop(columns=drop), region_dummies], axis=1)
    return model_df.reset_index(drop=True)
