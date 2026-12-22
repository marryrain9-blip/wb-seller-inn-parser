import sys

async def run():
    if len(sys.argv) < 2:
        print("usage: python wb_catalog.py <supplier_id>")
        return
    sid = sys.argv[1]

    registry = set()  
    async with async_playwright() as p:
        browser = await p.chromium.launch_persistent_context(
            os.path.abspath("wb_profile"), headless=False,
            viewport={"width": 1280, "height": 900})
        page = await browser.new_page()
        cap = Capturer(page)

        await page.goto("https://www.wildberries.ru", wait_until="domcontentloaded")
        await asyncio.sleep(3)

        await check_supplier(page, sid, registry, {"inn": 0, "no_inn": 0})

        await asyncio.sleep(3)
        await browser.close()


if __name__ == "__main__":
    try:
        asyncio.run(run())
    except KeyboardInterrupt:
        print("\nОстановлено.")