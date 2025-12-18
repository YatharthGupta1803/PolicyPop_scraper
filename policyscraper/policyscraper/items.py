# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class BillItem(scrapy.Item):
    title = scrapy.Field()
    status = scrapy.Field()
    introduced_date = scrapy.Field()
    highlights = scrapy.Field()
    analysis = scrapy.Field()
    source_url = scrapy.Field()
