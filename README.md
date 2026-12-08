# Recruitment Pipeline Tracker

[Live demo](https://recruitment-pipeline-tracker.vercel.app/)

A standalone dashboard and follow-up queue for 48 fictional candidate records. It compares source performance and hiring stages, filters follow-ups by date, priority, channel, and candidate or role, and downloads the filtered queue as CSV or the full Excel workbook.

## Run locally

Open `dist/index.html` in your browser. It includes the sample data and workbook and works offline. To rebuild the file after editing the template or replacing a data file, run `python3 build.py`.

## Files

- `index.template.html` contains the HTML, CSS, and browser logic.
- `data/candidates.json` contains fictional applicants.
- `data/recruitment-pipeline-tracker.xlsx` contains the Excel dashboard, follow-up queue, input table, and native PivotTable.
- `dist/index.html` is the self-contained production artifact.

## Example

On the default review date, the dashboard shows 48 applications, 37 active applicants, and 16 overdue follow-ups. Twenty-three of 28 screened candidates entered an interview (82.1%). Search for `C-010` to see one of the oldest follow-up actions.

## Maintenance checks

- [Filtered CSV export review](docs/export-review.md)
- [Offline rebuild verification](docs/rebuild-verification.md)

These are manual review procedures, not completed test results.

Additional manual scenarios: [date boundaries](docs/date-boundary-review.md) and [combined filters](docs/filter-combination-review.md).

## Conversion-rate interpretation

Treat a stage conversion as the number entering the next stage divided by the number eligible at the preceding stage, using the same cohort and review date. A zero eligible count yields an undefined rate, not zero percent. Do not compare rates from different cohort definitions without labeling the difference.
