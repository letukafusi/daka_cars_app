import pandas as pd

BRAND_FIX = {"Land": "Land Rover", "Rover": "Land Rover"}


def _num(s):
    """Keep digits only ('5 500 000 FCFA' -> 5500000)."""
    return pd.to_numeric(s.astype(str).str.replace(r"[^\d]", "", regex=True), errors="coerce")


def clean_gaaraas(df):
    d = df.copy()
    for c in ["year", "price", "mileage"]:
        d[c] = _num(d[c])
    d = d.dropna(subset=["year", "price", "mileage"])
    d[["year", "price", "mileage"]] = d[["year", "price", "mileage"]].astype("int64")
    fix = (d["brand"] == "Land") & d["model"].str.startswith("Rover")
    d.loc[fix, "model"] = d.loc[fix, "model"].str.replace(r"^Rover\s*", "", regex=True)
    d["brand"] = d["brand"].replace(BRAND_FIX)
    d["gearbox"] = d["gearbox"].astype("category")
    d[["model", "brand", "region"]] = d[["model", "brand", "region"]].astype("string")
    return d.drop_duplicates().reset_index(drop=True)


def clean_dakar(df):
    d = df.drop_duplicates().copy()
    for c in ["year", "price", "kms_driven"]:
        d[c] = _num(d[c])
    d = d[d["year"].between(1970, 2026) & d["price"].between(300_000, 150_000_000)].copy()
    d.loc[(d["kms_driven"] < 0) | (d["kms_driven"] > 1_500_000), "kms_driven"] = None
    d["kms_driven"] = d["kms_driven"].fillna(d["kms_driven"].median()).fillna(0)
    d["condition"] = d["kms_driven"].apply(lambda x: "New" if int(x) == 0 else "Used")
    for c in ["year", "price", "kms_driven"]:
        d[c] = d[c].astype("int64")
    for c in ["condition", "transmission", "fuel", "category"]:
        d[c] = d[c].astype("category")
    for c in ["brand", "model", "owner", "link_img"]:
        d[c] = d[c].astype("string")
    d["brand"] = d["brand"].replace(BRAND_FIX)
    return d.reset_index(drop=True)


def clean(source, df):
    return clean_gaaraas(df) if source == "Gaaraas" else clean_dakar(df)
