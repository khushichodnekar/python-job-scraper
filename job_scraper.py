
import requests
import csv
import argparse
import logging

from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urljoin

from dynamic_job_scraper import scrape_dynamic_jobs


# Logging configuration
logging.basicConfig(
    filename="scraper.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# Website URL
BASE_URL = "https://realpython.github.io/fake-jobs/"


# 1. Fetch job listings
def fetch_jobs():

    print("\nFetching job listings...")
    logger.info("Fetching jobs from %s", BASE_URL)

    try:
        response = requests.get(BASE_URL, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        job_cards = soup.find_all("div", class_="card-content")

        jobs = []

        for card in job_cards:

            title_element = card.find("h2", class_="title")
            company_element = card.find("h3", class_="company")
            location_element = card.find("p", class_="location")

            title = title_element.get_text(strip=True) if title_element else "Not available"

            company = company_element.get_text(strip=True) if company_element else "Not available"

            location = location_element.get_text(strip=True) if location_element else "Not available"

            apply_link = card.find("a", string="Apply")

            job_url = (
                urljoin(BASE_URL, apply_link.get("href", ""))
                if apply_link and apply_link.get("href")
                else "Not available"
            )

            job = {
                "title": title,
                "company": company,
                "location": location,
                "url": job_url
            }

            jobs.append(job)

        print(f"Fetched {len(jobs)} jobs.")
        logger.info("Successfully fetched %d jobs", len(jobs))

        return jobs

    except requests.exceptions.Timeout:
        logger.exception("Website request timed out")
        print("Error: Website request timed out.")

    except requests.exceptions.HTTPError as error:
        logger.exception("HTTP error occurred")
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        logger.exception("Request error occurred")
        print("Request Error:", error)

    return []


# 2. Filter jobs using a keyword
def filter_jobs(jobs, keyword):

    if not keyword:
        return jobs

    filtered_jobs = []

    for job in jobs:

        searchable_text = (
            job["title"] + " " +
            job["company"] + " " +
            job["location"]
        )

        if keyword.casefold() in searchable_text.casefold():
            filtered_jobs.append(job)

    return filtered_jobs


# 3. Remove duplicate jobs
def remove_duplicates(jobs):

    unique_jobs = []
    seen = set()

    for job in jobs:

        key = (
            job["title"].casefold(),
            job["company"].casefold(),
            job["location"].casefold()
        )

        if key not in seen:
            seen.add(key)
            unique_jobs.append(job)

    return unique_jobs


# 4. Save jobs into CSV
def save_to_csv(jobs, filename):

    output_path = Path(filename)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = ["title", "company", "location", "url"]

    with output_path.open("w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(jobs)

    print(f"\nSaved {len(jobs)} jobs to {output_path}")
    logger.info("Saved %d jobs to %s", len(jobs), output_path)


# 5. Main application
def main():

    parser = argparse.ArgumentParser(
        description="Python Job Scraper CLI"
    )

    parser.add_argument(
        "--keyword",
        type=str,
        help="Filter jobs using a keyword"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="data/jobs.csv",
        help="CSV output file path"
    )

    parser.add_argument(
        "--mode",
        choices=["static", "dynamic"],
        default="static",
        help="Choose static or dynamic scraping"
    )

    args = parser.parse_args()

    print("\n========== JOB SCRAPER ==========")

    logger.info("========== SCRAPER STARTED ==========")
    logger.info("Scraping mode: %s", args.mode)

    try:
        if args.mode == "static":
            jobs = fetch_jobs()
        else:
            jobs = scrape_dynamic_jobs()
            logger.info("Playwright fetched %d jobs", len(jobs))

        logger.info("Total jobs fetched: %d", len(jobs))

        filtered_jobs = filter_jobs(jobs, args.keyword)
        logger.info("Jobs after filtering: %d", len(filtered_jobs))

        unique_jobs = remove_duplicates(filtered_jobs)
        logger.info("Jobs after duplicate removal: %d", len(unique_jobs))

        save_to_csv(unique_jobs, args.output)

        print("\n========== SCRAPING SUMMARY ==========")

        print("Jobs fetched:", len(jobs))
        print("Jobs after filtering:", len(filtered_jobs))
        print("Unique jobs:", len(unique_jobs))

        print("\nScraping completed!")

        logger.info("Scraping completed successfully")
        
    except Exception:
        logger.exception("Unexpected error during scraping")
        raise

    finally:
        logger.info("========== SCRAPER FINISHED ==========")


if __name__ == "__main__":
    main()
