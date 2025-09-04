# Glassesshop Scraper

A small, focused Scrapy project that scrapes the **bestsellers** page from \[glassesshop.com] and yields product records: `name`, `price`, `image_url`, and `product_url`.
This project is intentionally lightweight — **no Selenium or browser automation required**.

---

## Features

* Pure-Scrapy spider — fast and easy to run
* Clean item output (JSON / CSV)
* Minimal dependencies and simple setup
* Notes for maintainers about selectors and troubleshooting

---

## Quick start

### Prerequisites

* Python 3.8+
* Git (optional)

### Install

Create and activate a virtual environment, then install Scrapy:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
# source .venv/bin/activate

pip install scrapy
```

You can also create a `requirements.txt` containing:

```
scrapy>=2.6
```

and install with `pip install -r requirements.txt`.

---

## Project layout (recommended)

```
glassesshop/
├─ glassesshop/                   # Scrapy project package
│  ├─ spiders/
│  │  └─ glasses_spider.py        # main spider
│  ├─ settings.py                 
│  └─ __init__.py
├─ requirements.txt
├─ README.md
└─ .gitignore
```

---

## Spider (what runs)

Copy this into `glassesshop/spiders/glasses_spider.py`:

```python
import scrapy

class GlassesSpider(scrapy.Spider):
    name = "glasses"
    allowed_domains = ["www.glassesshop.com"]

    async def start(self):
        yield scrapy.Request(
            url="https://www.glassesshop.com/bestsellers",
            callback=self.parse,
            headers={
                "User-Agent": "#add your user agent here"
            })
        
    def parse(self, response):
        for product in response.xpath('//div[@class="home-product text-center"]'):
            yield {
                'name': product.xpath('.//div/div/div[1]/span[1]/text()').get(),
                'price': product.xpath('.//div/div/div[1]/span[2]/span/text()').get(),
                'image_url': product.xpath('.//div/div/a[1]/div[2]/span[@data-product]/@data-product').get(),
                'product_url': response.urljoin(product.xpath('.//div/div/a[1]/@href').get())
            }

```

---

## Run

From the Scrapy project root (where `scrapy.cfg` lives):

```bash
# Run the spider
scrapy crawl glasses

# Save output to JSON
scrapy crawl glasses -o results.json

# Save output to CSV
scrapy crawl glasses -o results.csv
```

---

## Example output (JSON)

```json
{
  "name": "Aviator Sunglasses",
  "price": "$19.99",
  "image_url": "https://cdn.glassesshop.com/..../image.jpg",
  "product_url": "https://www.glassesshop.com/product/123"
}
```

---

## Notes on selectors

* The spider uses XPath selectors targeted at the current site structure (`.home-product text-center`). If the site markup changes, update these XPaths.
* In some cases `image_url` may contain encoded data or JSON; verify the value before depending on it in production.

---

## Quick troubleshooting

* **Spider not listed / doesn't run**

  * Ensure the file is inside `glassesshop/spiders/` and class `name = "glasses"` is set. Run `scrapy list` to confirm the spider name.

* **Selectors return `None`**

  * Test interactively with `scrapy shell "https://www.glassesshop.com/bestsellers"` and run your XPath expressions to debug.

* **403 / blocked**

  * Add or rotate `User-Agent` headers and respect rate limits. Consider `DOWNLOAD_DELAY` in `settings.py` if you see rate limiting.

---

## Testing & CI suggestions

* For CI, avoid hitting the live site. Use a small local HTML fixture and run the spider against it as a smoke test.
* You can run `scrapy crawl glasses -o /tmp/out.json` in CI and validate the resulting file contains expected keys.

---

## Contributing

1. Fork the repo
2. Create a branch `feature/your-change`
3. Add tests (where applicable)
4. Open a PR with a clear description and steps to reproduce

Checklist for PRs:

* [ ] Code runs locally
* [ ] Selectors validated against a page snapshot or fixture
* [ ] README updated if behavior or usage changed

---

## License

This project is provided under the **MIT License** — add a `LICENSE` file with the MIT text if you wish to publish this repo publicly.

---

---
