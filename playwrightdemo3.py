# Find top 10 AI tools for automation and store in a text file.
import asyncio
from playwright.async_api import async_playwright

async def scrape_ai_tools():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # set False to watch/debug
        page = await browser.new_page()

        # Step 1: Go to Bing
        await page.goto("https://www.bing.com")

        # Step 2: Wait for search box (use Bing's id)
        await page.wait_for_selector("#sb_form_q")
        await page.wait_for_timeout(3000)
        await page.fill("#sb_form_q", "Top 10 AI tools for automation testing")
        await page.press("#sb_form_q", "Enter")

        # Step 3: Wait for results and use XPath for the first result link
        await page.wait_for_selector("xpath=//*[@id='b_results']/li[1]/h2/a")
        guru99_link = await page.query_selector("xpath=//*[@id='b_results']/li[1]/h2/a")
        guru99_url = await guru99_link.get_attribute("href")

        if not guru99_url:
            print("Guru99 link not found.")
            await browser.close()
            return

        print(f"Found Guru99 link: {guru99_url}")

        # Step 4: Go to Guru99 page
        await page.goto(guru99_url)
        await page.wait_for_load_state("networkidle")

        # Step 5: Extract AI tools (likely in <h2>/<h3>/<li>)
        tools = []
        elements = await page.query_selector_all("h2, h3, li")
        for el in elements:
            text = await el.inner_text()
            if text and ("AI" in text or "Tool" in text):
                tools.append(text.strip())

        # Step 6: Save to text file
        with open("top10_ai_tools.txt", "w") as f:
            for tool in tools[:10]:
                f.write(tool + "\n")

        print("Top 10 AI tools saved to top10_ai_tools.txt")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(scrape_ai_tools())
