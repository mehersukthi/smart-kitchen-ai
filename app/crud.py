from app.database import db

collection = db["inventory"]

async def add_item(item: dict):
    result = await collection.insert_one(item)
    return str(result.inserted_id)

async def get_items():
    items = await collection.find().to_list(100)
    return items

async def update_item(item_id, update_data: dict):
    result = await collection.update_one({"_id": item_id}, {"$set": update_data})
    return result.modified_count

async def delete_item(item_id):
    result = await collection.delete_one({"_id": item_id})
    return result.deleted_count