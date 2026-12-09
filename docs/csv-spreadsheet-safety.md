# CSV spreadsheet safety review

The dashboard exports a filtered candidate queue. Before replacing the fictional dataset with other data, review spreadsheet formula injection.

1. In a disposable copy, enter a fictional candidate name beginning with `=1+1`, `+1+1`, `-1+1` or `@SUM(1,1)`.
2. Export the filtered queue and inspect the raw CSV in a text editor.
3. Open it in a disposable spreadsheet and check whether the values are treated as text, not formulas.
4. Check ordinary names with commas, quotes and line breaks for correct CSV escaping.

CSV quoting alone does not prevent spreadsheet formula evaluation. If mitigation is needed, neutralize untrusted formula-like text fields at export, preserving numeric fields and documenting any added prefix. Never use real candidate details for this review.

This is a proposed manual test, not a verified security result.
