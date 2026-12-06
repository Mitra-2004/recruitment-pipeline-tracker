# Filtered queue export review

Open dist/index.html and record the visible follow-up count using a fixed review date. Apply a priority and channel filter, then export the filtered CSV. Compare its data-row count and candidate IDs with the visible queue. Repeat with a search matching no candidates; no unrelated candidate rows should appear.

Check that commas, quotes and line breaks in fictional fields are correctly escaped. Review spreadsheet formula-like values before opening any CSV containing external inputs.

The full workbook download is a separate artifact and is not expected to reflect the current browser filters. These checks have not been executed here.
