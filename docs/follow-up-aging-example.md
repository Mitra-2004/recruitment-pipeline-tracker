# Follow-up aging

For a fictional review date of 2026-12-11, classify an open action due 2026-12-10 as overdue by one calendar day, an action due 2026-12-11 as due today, and an action due 2026-12-12 as upcoming. Completed actions should not be counted as outstanding; missing dates should be reported separately rather than interpreted as overdue.

Use date-only arithmetic in the intended business timezone and compare the same review date in exports and dashboard filters. These are proposed acceptance examples; confirm the application's exact status conventions before marking a test passed.
