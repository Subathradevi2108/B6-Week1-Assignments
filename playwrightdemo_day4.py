#!/usr/bin/env python3
import asyncio
import pyautogui
from playwright.async_api import async_playwright

async def fetch_gold_rate():
    async with async_playwright() as p:
        # Launch Chromium browser in headless mode
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        # Perform Bing search
        query = "gold rate today"
        await page.goto(f"https://www.bing.com/search?q={query}")

        # Wait for the finance widget or main result to appear
        # Bing often shows the gold price in a finance card with class 'b_focusLabel'
        await page.wait_for_timeout(2000)  # small pause to let page load

        # Try extracting the finance widget text
        try:
            gold_info = await page.inner_text("div.b_focusLabel")
        except:
            # Fallback: grab the whole visible text
            gold_info = await page.inner_text("body")

        # Save extracted info to file
        with open("gold_rate_info28.txt", "w", encoding="utf-8") as f:
            f.write(gold_info)

        print("Gold rate information saved to gold_rate_info28.txt")
        open("Gold rate information saved to gold_rate_info28.txt")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(fetch_gold_rate())
