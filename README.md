# Task 01 — Prepare Time Series

## Project context
This is a simulated demand-forecasting practice task. The supplied practice data is fictional.

## Input files
- `practice-data_original.csv` — unchanged copy of the supplied practice input.
- `data-dictionary.csv` — field meanings supplied with the task.
- `validation-template.csv` — supplied validation template structure.

## Tools
- Python 3
- pandas

## Steps performed
1. Read the supplied CSV.
2. Parsed `date` as a date value and trimmed whitespace from `sku`.
3. Checked required fields for missing values.
4. Checked duplicate `(date, sku)` combinations.
5. Sorted records by `sku`, then `date` (ascending).
6. Scanned each SKU in chronological order. For each current observation, compared its date only with the previous observed date for that SKU. If the difference exceeded one day, the intervening dates were written to `gap_report.csv`.
7. Saved the prepared output as `clean_series.csv`.
8. Ran three validation cases and recorded expected result, observed result and evidence in `validation_results.csv`.

## Assumptions and decisions
- **Daily frequency:** The task asks to detect time-series gaps but does not specify a frequency. The data contains consecutive calendar dates, so daily frequency is assumed for gap detection.
- **Series key:** Each SKU is treated as a separate time series.
- **Sort order:** SKU ascending, then date ascending.
- **Duplicate key:** A `(date, sku)` pair is expected to be unique. The supplied data has no duplicate pairs.
- **Units constraint:** Demand units are assumed to be non-negative. A synthetic negative-units record is used to test this constraint.
- **Promotion:** The supplied values are 0/1; they are retained as supplied and checked against those observed categories.
- **Missing values:** No missing values were found in the supplied input. Missing values are not silently imputed or replaced.
- **Gap handling:** No rows are fabricated for missing dates. Any detected gaps are documented in `gap_report.csv`.

## Results
- Input records: 160
- Output records: 160
- SKUs: 3
- Duplicate `(date, sku)` pairs: 0
- Missing values by field: date=0, sku=0, units=0, promotion=0
- Gap intervals detected: 0

### Per-SKU coverage
| sku    |   records | first_date          | last_date           |
|:-------|----------:|:--------------------|:--------------------|
| SKU-01 |        54 | 2026-01-01 00:00:00 | 2026-02-23 00:00:00 |
| SKU-02 |        53 | 2026-01-01 00:00:00 | 2026-02-22 00:00:00 |
| SKU-03 |        53 | 2026-01-01 00:00:00 | 2026-02-22 00:00:00 |

## Validation
See `validation_results.csv` for the three cases:
- T01 — normal supplied input
- T02 — empty input (synthetic test)
- T03 — negative units constraint violation (synthetic test)

The synthetic validation records are tests only and are not appended to the clean series.

## Limitations
- The daily frequency is an assumption based on the observed date pattern; the task files do not explicitly define a frequency.
- Gap detection can only identify gaps between observed dates. It does not infer demand values for missing dates.
- No forecasting model is built in this task; the deliverable is prepared time-series data.
- The source dataset contains 160 fictional practice records, so results should not be interpreted as real-world demand.

## Reproduction
Place `practice-data_original.csv` beside `prepare_time_series.py`, then run:

```bash
python prepare_time_series.py
```

The script writes `clean_series.csv` and `gap_report.csv`. Validation details are documented in `validation_results.csv`.
