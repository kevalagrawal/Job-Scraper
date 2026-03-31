from playwright.sync_api import sync_playwright

def scrape_jobs():
    all_jobs = []
    seen_links = set()   # for duplicate removal

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(storage_state="session.json")
        page = context.new_page()

        MAX_PAGES = 5  # you can increase later

        for page_num in range(1, MAX_PAGES + 1):

            url = f"https://internshala.com/jobs/jobs-in-vaodara/page-{page_num}"
            print(f"\n🔄 Scraping Page {page_num}...")

            page.goto(url)
            page.wait_for_load_state("networkidle")

            try:
                page.wait_for_selector(".individual_internship", timeout=5000)
            except:
                print("❌ No more jobs found. Stopping...")
                break

            jobs = page.query_selector_all(".individual_internship")
            print(f"✅ Found {len(jobs)} jobs on page {page_num}")

            for job in jobs:
                try:
                    # --- SAFE EXTRACTION FUNCTIONS ---
                    def safe_text(selector):
                        element = job.query_selector(selector)
                        return element.inner_text().strip() if element else "N/A"

                    def safe_attr(selector, attr):
                        element = job.query_selector(selector)
                        return element.get_attribute(attr) if element else None

                    # --- Extract fields safely ---
                    title = safe_text(".job-internship-name")
                    company = safe_text(".company-name")
                    location = safe_text(".row-1-item.locations a")

                    # stipend (fallback strategy)
                    stipend = safe_text(".row-1-item .desktop")
                    if stipend == "N/A":
                        stipend = safe_text(".stipend")

                    # link
                    href = safe_attr("a", "href")
                    link = f"https://internshala.com{href}" if href else "N/A"

                    # 🚫 skip invalid jobs
                    if title == "N/A" or link == "N/A":
                        print("⚠️ Skipping incomplete job")
                        continue

                    # 🚫 skip duplicates
                    if link in seen_links:
                        continue
                    seen_links.add(link)

                    job_data = {
                        "title": title,
                        "company": company,
                        "location": location,
                        "stipend": stipend,
                        "link": link
                    }

                    all_jobs.append(job_data)

                except Exception as e:
                    print("⚠️ Error parsing job:", e)

        browser.close()

    print(f"\n🎯 Total unique jobs scraped: {len(all_jobs)}")
    return all_jobs


if __name__ == "__main__":
    scrape_jobs()