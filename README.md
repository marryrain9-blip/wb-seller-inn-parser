# wb-seller-inn-parser
Bypasses the WB output based on 3 sorting criteria. Intercepts the supplier_id from the cards. Uses the sid to pull the INN and OGRN from the JSON supplier-by-id. Keeps records with the INN for 23*. Writes wb_inn_map.csv.

Not prices. Not products. Not reviews. This is available in 10 other WB parsers. Here — sellers, INN, region.

Required: Python 3.10+. Playwright: playwright install chromium. Your own file wb_catalog_queue.txt with links to WB categories.

 License: MIT — details in the LICENSE file.
