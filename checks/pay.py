from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(**p.devices["iPhone 13"])
    page.goto("http://localhost:4173")
    page.wait_for_load_state("networkidle")
    page.screenshot(path="phone.png")
    try:
        page.get_by_role("button", name="Pay now").click(timeout=2000)
        page.get_by_text("Thank you").wait_for(timeout=2000)
        print("PASS  Pay now works on a phone")
    except Exception as e:
        why = [l.strip(" -") for l in str(e).splitlines() if "intercepts" in l]
        print("FAIL  Pay now doesn't work on a phone")
        print("     ", why[0] if why else e)
    browser.close()
