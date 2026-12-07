
# Python Job Scraper

A command-line job scraping application built using Python. It supports two scraping modes: static scraping with Requests and BeautifulSoup, and browser-based scraping with Playwright.


## Technologies Used

- Python
- Requests
- BeautifulSoup
- Playwright
- CSV
- Argparse
- Logging

## Project Structure

```text
job-scraper/
│
├── job_scraper.py
├── dynamic_job_scraper.py
├── scraper.log
├── requirements.txt
│
└── data/
    └── jobs.csv
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd job-scraper
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install the Playwright browser:

```bash
python -m playwright install chromium
```

## Usage

### Static scraping

```bash
python job_scraper.py --mode static
```

### Browser-based scraping

```bash
python job_scraper.py --mode dynamic
```

### Filter jobs using a keyword

```bash
python job_scraper.py --mode static --keyword python
```

```bash
python job_scraper.py --mode dynamic --keyword python
```

### Specify a custom CSV output file

```bash
python job_scraper.py --mode static --output data/python_jobs.csv
```

## Output

Scraped job information is exported to a CSV file containing:

- Job title
- Company name
- Location
- Application URL

The default output file is `data/jobs.csv`.

Scraping logs are stored in `scraper.log`.

## Practice Website

This project uses the [Real Python Fake Jobs website](https://realpython.github.io/fake-jobs/) for practice.

**Note:** The practice website contains static HTML listings. Playwright mode demonstrates browser-based extraction, but this project has not yet been tested against a JavaScript-rendered job listing website.

## Disclaimer

This project is intended for educational purposes. Always respect website terms of service, robots.txt guidance, and applicable scraping policies when working with real websites.
