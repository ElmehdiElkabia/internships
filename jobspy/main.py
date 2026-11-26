"""Find recent software internships in Morocco and export them to CSV."""

import argparse
from pathlib import Path

import pandas as pd
from jobspy import scrape_jobs


SEARCH_TERMS = (
    "stage développement web",
    "stage software engineer",
    "stage full stack",
    "full stack developer intern",
    "frontend developer intern",
    "backend developer intern",
    "stage devops",
    "software engineer intern",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--linkedin", action="store_true", help="Run one LinkedIn search.")
    args = parser.parse_args()

    sites = ["linkedin"] if args.linkedin else ["linkedin", "indeed"]
    search_terms = SEARCH_TERMS[:1] if args.linkedin else SEARCH_TERMS
    filename = "linkedin_jobs.csv" if args.linkedin else "jobs.csv"
    output = Path(__file__).with_name(filename)

    results = []
    for term in search_terms:
        batch = scrape_jobs(
            site_name=sites,
            search_term=term,
            location="Morocco",
            country_indeed="Morocco",
            hours_old=48,
            results_wanted=20,
            verbose=1,
        )
        results.append(batch)
        linkedin_error = batch.attrs.get("errors", {}).get("linkedin", "")
        if "429" in linkedin_error and "indeed" in sites:
            print("LinkedIn rate-limited this run. Continuing the remaining searches on Indeed.")
            sites = ["indeed"]

    internships = pd.concat(results, ignore_index=True)
    if not internships.empty:
        internships = internships.drop_duplicates(subset=["job_url"])

    internships.to_csv(output, index=False)
    print(f"Found {len(internships)} internships. Saved to {output}")
    if not internships.empty:
        print(internships["site"].value_counts().to_string())


if __name__ == "__main__":
    main()
