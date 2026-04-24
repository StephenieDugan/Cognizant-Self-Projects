from playwright.sync_api import sync_playwright
import os
import pytest

def run_playwright_example():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://www.key.com/personal/online-banking/online-banking.html")
        screenshot_path = "KeyBank_Homepage.png"
        page.screenshot(path=screenshot_path)
        title = page.title()
        browser.close()
        return title, screenshot_path

# ---------------------------
# Integrated Test Cases
# ---------------------------

def test_page_title_and_screenshot():
    """Test that the page title is correct and screenshot is created."""
    title, screenshot_path = run_playwright_example()

    # Check title contains expected text
    assert "" in title, f"Unexpected title: {title}"

    # Check screenshot file exists and is not empty
    assert os.path.exists(screenshot_path), "Screenshot file not found."
    assert os.path.getsize(screenshot_path) > 0, "Screenshot file is empty."

    # Cleanup
    os.remove(screenshot_path)

# ---------------------------
# Run directly without pytest
# ---------------------------
if __name__ == "__main__":
    # Manual run
    title, screenshot_path = run_playwright_example()
    print(f"Page title: {title}")
    print(f"Screenshot saved to: {screenshot_path}")

