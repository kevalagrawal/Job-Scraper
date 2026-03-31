import datetime

from scraper.jobs import scrape_jobs
from db.mongo import save_jobs

def run_pipeline():
    print(f"\n⏰ Run started at: {datetime.datetime.now()}")

    jobs = scrape_jobs()
    save_jobs(jobs)

    print(f"✅ Run completed at: {datetime.datetime.now()}")

if __name__ == "__main__":
    run_pipeline()