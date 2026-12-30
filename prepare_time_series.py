from pathlib import Path
import pandas as pd

INPUT = Path("practice-data_original.csv")
OUTPUT = Path("clean_series.csv")
GAPS = Path("gap_report.csv")

def prepare():
    if not INPUT.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT}")
    df = pd.read_csv(INPUT)
    required = {"date", "sku", "units", "promotion"}
    missing_cols = required - set(df.columns)
    if missing_cols:
        raise ValueError(f"Missing required columns: {sorted(missing_cols)}")
    if df.empty:
        raise ValueError("Input is empty; no clean series was created.")

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["sku"] = df["sku"].astype("string").str.strip()
    if df["date"].isna().any():
        raise ValueError("Invalid or missing date found.")
    if df["sku"].isna().any() or (df["sku"] == "").any():
        raise ValueError("Missing or blank SKU found.")
    if df["units"].isna().any() or (df["units"] < 0).any():
        raise ValueError("Units must be present and non-negative.")
    if df["promotion"].isna().any() or not df["promotion"].isin([0, 1]).all():
        raise ValueError("Promotion must be 0 or 1.")
    if df.duplicated(["date", "sku"]).any():
        raise ValueError("Duplicate date/SKU pair found.")

    df = df.sort_values(["sku", "date"], kind="stable").reset_index(drop=True)
    gaps = []
    for sku, group in df.groupby("sku", sort=True):
        previous = None
        for current in group["date"]:
            if previous is not None:
                days = (current - previous).days
                if days > 1:
                    missing = pd.date_range(previous + pd.Timedelta(days=1),
                                            current - pd.Timedelta(days=1), freq="D")
                    gaps.append({
                        "sku": sku,
                        "previous_observed_date": previous.strftime("%Y-%m-%d"),
                        "current_observed_date": current.strftime("%Y-%m-%d"),
                        "missing_days": days - 1,
                        "missing_dates": ";".join(d.strftime("%Y-%m-%d") for d in missing)
                    })
            previous = current

    df["date"] = df["date"].dt.strftime("%Y-%m-%d")
    df.to_csv(OUTPUT, index=False)
    pd.DataFrame(gaps, columns=[
        "sku", "previous_observed_date", "current_observed_date",
        "missing_days", "missing_dates"
    ]).to_csv(GAPS, index=False)
    print(f"Saved {len(df)} rows to {OUTPUT}; detected {len(gaps)} gap intervals.")

if __name__ == "__main__":
    prepare()
