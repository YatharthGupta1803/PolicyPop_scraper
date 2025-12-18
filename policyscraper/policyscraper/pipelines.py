import certifi
from pymongo import MongoClient


class MongoPipeline:
    def __init__(self, mongo_uri, mongo_db):
        self.mongo_uri = mongo_uri
        self.mongo_db = mongo_db

    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            mongo_uri=crawler.settings.get("MONGO_URI"),
            mongo_db=crawler.settings.get("MONGO_DATABASE"),
        )

    def open_spider(self, spider):
        self.client = MongoClient(
            self.mongo_uri,
            tls=True,
            tlsCAFile=certifi.where()
        )
        self.db = self.client[self.mongo_db]
        self.collection = self.db["bills"]

    def close_spider(self, spider):
        self.client.close()

    def process_item(self, item, spider):
        self.collection.update_one(
            {"source_url": item["source_url"]},
            {"$set": dict(item)},
            upsert=True
        )
        return item
