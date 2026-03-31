def scrape_jobs():
    all_jobs = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="session.json")
        page = context.new_page()

        MAX_PAGES = 3  # start small (later increase)

        for page_num in range(1, MAX_PAGES + 1):

            url = f"https://internshala.com/jobs/jobs-in-ahmedabad/page-{page_num}"
            print(f"\nScraping Page {page_num}...")

            page.goto(url)
            page.wait_for_load_state("networkidle")

            try:
                page.wait_for_selector(".individual_internship", timeout=5000)
            except:
                print("No more jobs found. Stopping...")
                break

            jobs = page.query_selector_all(".individual_internship")

            print(f"Found {len(jobs)} jobs on page {page_num}")

            for job in jobs:
                try:
                    title = job.query_selector(".job-internship-name").inner_text()
                    company = job.query_selector(".company-name").inner_text()

                    location = job.query_selector(".row-1-item.locations a")
                    location = location.inner_text() if location else "N/A"

                    stipend = job.query_selector(".row-1-item .desktop")
                    stipend = stipend.inner_text() if stipend else "N/A"

                    link = job.query_selector("a")
                    link = "https://internshala.com" + link.get_attribute("href") if link else "N/A"

                    job_data = {
                        "title": title,
                        "company": company,
                        "location": location,
                        "stipend": stipend,
                        "link": link
                    }

                    all_jobs.append(job_data)

                except Exception as e:
                    print("Error parsing job:", e)

        browser.close()

    print(f"\nTotal jobs scraped: {len(all_jobs)}")
    return all_jobs