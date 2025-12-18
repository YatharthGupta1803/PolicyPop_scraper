from fastapi import APIRouter
from app.db import bills_collection
from bson import ObjectId

router = APIRouter(prefix="/bills", tags=["Bills"])


def serialize_bill(bill):
    bill["_id"] = str(bill["_id"])
    return bill


@router.get("/")
def get_all_bills(limit: int = 20):
    bills = bills_collection.find().limit(limit)
    return [serialize_bill(b) for b in bills]


@router.get("/passed")
def get_passed_bills(limit: int = 20):
    bills = bills_collection.find(
        {"highlights": {"$regex": "Passed", "$options": "i"}}
    ).limit(limit)
    return [serialize_bill(b) for b in bills]


@router.get("/{bill_id}")
def get_bill(bill_id: str):
    bill = bills_collection.find_one({"_id": ObjectId(bill_id)})
    if not bill:
        return {"error": "Bill not found"}
    return serialize_bill(bill)
