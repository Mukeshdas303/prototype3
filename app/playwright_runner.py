from playwright.async_api import async_playwright

# 🔴 PASTE YOUR GOOGLE FORM URL HERE
GOOGLE_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSe_r17GGZrK6oq2YKcwvy6x9RD97FVKF5LMSpmkEjOMxxWckw/viewform?usp=dialog"


async def run_steps(steps, screenshot_name: str):
    async with async_playwright() as p:
        # Visible browser so you can SEE it filling
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        # Open Google Form
        await page.goto(GOOGLE_FORM_URL)
        await page.wait_for_timeout(3000)

        for step in steps:
            action = step.action.lower()

            if action == "fill":
                # Text fields (Name, Email, Phone number)
                await page.get_by_label(step.target).fill(step.value)

            elif action == "select":
                # Dropdown (Animal)
                await page.get_by_label(step.target).click()
                await page.wait_for_timeout(500)
                await page.get_by_text(step.value, exact=True).click()

            elif action == "click":
                # Submit button
                await page.get_by_text(step.target).click()

            await page.wait_for_timeout(800)

        # Screenshot proof
        await page.screenshot(
            path=f"screenshots/{screenshot_name}.png"
        )

        await browser.close()
