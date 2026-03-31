from playwright.sync_api import sync_playwright

def login_and_save_session():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # keep visible for first time
        context = browser.new_context()

        page = context.new_page()
        page.goto("https://internshala.com/login")

        # Wait for page load
        page.wait_for_load_state("networkidle")

        # Fill credentials
        page.fill("input[name='email']", "kevalagrawal91@gmail.com")
        page.fill("input[name='password']", "Internshala@12")

        # Click login
        page.click("button[type='submit']")

        # Wait for login to complete
        page.wait_for_load_state("networkidle")

        # Save session
        context.storage_state(path="session.json")

        print("✅ Session saved successfully!")

        browser.close()


if __name__ == "__main__":
    login_and_save_session()