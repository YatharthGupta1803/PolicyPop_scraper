import scrapy
import re
from policyscraper.items import BillItem


def clean_text(text_list):
    if not text_list:
        return ""
    text = " ".join(t.strip() for t in text_list if t.strip())
    return re.sub(r"\s+", " ", text).strip()


class PrsBillsSpider(scrapy.Spider):
    name = "prs_bills"
    allowed_domains = ["prsindia.org"]

    MAX_PAGES = 5  # safety limit

    # ---------- ENTRY POINT (Scrapy 2.13+) ----------
    async def start(self):
        yield scrapy.Request(
            url="https://prsindia.org/billtrack",
            callback=self.parse_list,
            meta={"page": 0}
        )

    # ---------- BILL LISTING PAGE ----------
    def parse_list(self, response):
        page = response.meta.get("page", 0)

        if page >= self.MAX_PAGES:
            return

        bills = response.xpath("//div[contains(@class,'views-row')]")
        self.logger.warning(f"FOUND {len(bills)} BILL ROWS")

        for bill in bills:
            link = bill.xpath(".//h3/a/@href").get()

            # robust status check
            status = bill.xpath(
                ".//*[contains(normalize-space(text()), 'Passed')]/text()"
            ).get()

            if not link or not status:
                continue

            self.logger.warning(f"FOLLOWING PASSED BILL: {link}")

            yield scrapy.Request(
                url=response.urljoin(link),
                callback=self.parse_bill
            )

        # pagination
        next_page = response.xpath("//a[@rel='next']/@href").get()
        if next_page:
            yield scrapy.Request(
                url=response.urljoin(next_page),
                callback=self.parse_list,
                meta={"page": page + 1}
            )

    # ---------- BILL DETAIL PAGE ----------
    def parse_bill(self, response):
        item = BillItem()

        # ✅ TITLE — EXACT XPATH YOU PROVIDED
        title = response.xpath(
            "//*[@id='block-system-main']/article/div[1]/div/div/h2/a/text()"
        ).get()
        item["title"] = title.strip() if title else ""

        # ✅ FULL BILL CONTENT
        raw_text = response.xpath(
            "//*[@id='block-system-main']//article//text()"
        ).getall()

        body = clean_text(raw_text)

        if not body or len(body) < 200:
            return

        # MVP split
        mid = len(body) // 2
        item["highlights"] = body[:mid]
        item["analysis"] = body[mid:]
        item["source_url"] = response.url

        yield item

