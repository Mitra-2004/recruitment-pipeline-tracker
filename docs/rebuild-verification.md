# Offline build verification

Run python3 build.py from the repository root. Review git diff --stat and git diff -- dist/index.html before committing generated changes. Open the rebuilt artifact with network access disabled and confirm the dashboard, filtering, CSV download and workbook download remain usable. Compare the default counts with the README when using the unchanged sample dataset. Do not treat a successful build as evidence that browser interactions were tested.
