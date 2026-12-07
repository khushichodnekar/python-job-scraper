
from playwright.sync_api import sync_playwright
from urllib.parse import urljoin


def scrape_dynamic_jobs():

    url = "https://realpython.github.io/fake-jobs/"

    jobs = []

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(url, wait_until="domcontentloaded")

        page.locator(".card-content").first.wait_for()

        job_cards = page.locator(".card-content")

        for i in range(job_cards.count()):

            card = job_cards.nth(i)

            title = card.locator("h2.title").inner_text()

            company = card.locator("h3.company").inner_text()

            location = card.locator("p.location").inner_text()

            apply_link = card.locator("a").filter(has_text="Apply")

            job_url = (
                urljoin(url, apply_link.get_attribute("href"))
                if apply_link.count() > 0
                else "Not available"
            )

            jobs.append({
                "title": title.strip(),
                "company": company.strip(),
                "location": location.strip(),
                "url": job_url
            })

        browser.close()

    print(f"Playwright extracted {len(jobs)} jobs.")

    return jobs
