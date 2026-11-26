# Morocco Software Internship Search

This script searches LinkedIn and Indeed for software internships posted in Morocco in the past 48 hours. It combines results from eight French and English queries, removes duplicate job URLs, and saves the listings to `jobspy/jobs.csv`.

## Setup and run

Use Python 3.10 or later. From the repository root, run:

```bash
python3 -m venv jobspy/.venv
jobspy/.venv/bin/python -m pip install "python-jobspy==1.5.0"
jobspy/.venv/bin/python jobspy/main.py
```

The script prints the number of listings saved from each board. If LinkedIn returns HTTP 429, the script keeps the results it has already fetched and continues the remaining searches on Indeed.

To run a single LinkedIn search, use:

```bash
jobspy/.venv/bin/python jobspy/main.py --linkedin
```

This writes to `jobspy/linkedin_jobs.csv`.
