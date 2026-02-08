from playwright.async_api import async_playwright
import asyncio

GOOGLE_FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSe_r17GGZrK6oq2YKcwvy6x9RD97FVKF5LMSpmkEjOMxxWckw/viewform?usp=dialog"

async def run_steps(steps, screenshot_name):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto(GOOGLE_FORM_URL)
        await page.wait_for_timeout(2000)

        for step in steps:
            if step.action == "fill":
                await page.get_by_label(step.target).fill(step.value)

            elif step.action == "select":
                await page.get_by_label(step.target).click()
                await page.wait_for_timeout(500)
                await page.get_by_text(step.value, exact=True).click()

            elif step.action == "click":
                await page.get_by_text(step.target).click()

            await page.wait_for_timeout(800)

        await page.screenshot(path=f"screenshots/{screenshot_name}.png")
        await browser.close()
