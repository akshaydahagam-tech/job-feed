# Notes
- Broke: `min_years` read the LAST number ("0-2 yrs" -> 2, "1-3 years" -> 3), so freshers were dropped (132 -> 164 posts in the feed after the fix).
- Broke: `normalize_city` looked up aliases case-sensitively, so "Bangalore"/"Gurgaon"/"Delhi" never mapped.
- Broke: `dedupe` keyed on raw company/title/city; now lowercased and uses the normalized city (94 duplicates removed, 25 only differ by utm params; URL is not in the key).
- Added: `search(jobs, city, role_contains, fresher_only=True)`, newest first; city matched after normalization.
- Added: Flask `app.py` serving `GET /jobs?city=Pune&q=analyst` (+ `fresher_only=false`), Procfile for gunicorn; `load()` path no longer depends on cwd.
- Added: empty `conftest.py` so plain `pytest -q` finds the package; extra tests in `tests/test_search.py`. Original tests untouched.
- Threw away: filtering by title (17 "Senior ..." posts marked Fresher/Internship stay in; spec says years only) and a frontend (one track only).
- Not done: deployment and GitHub push (no credentials in my sandbox).
