from fastapi import APIRouter, HTTPException
from bson import ObjectId
from app.models import InventoryItem
from app import crud

router = APIRouter()

@router.post("/", response_model=dict)
async def create_item(item: InventoryItem):
    item_dict = item.dict()
    inserted_id = await crud.add_item(item_dict)
    return {"id": inserted_id, "message": "Item added successfully"}

@router.get("/", response_model=list)
async def list_items():
    return await crud.get_items()

@router.put("/{item_id}", response_model=dict)
async def update_item(item_id: str, item: InventoryItem):
    updated = await crud.update_item(ObjectId(item_id), item.dict())
    if updated:
        return {"message": "Item updated successfully"}
    raise HTTPException(status_code=404, detail="Item not found")

@router.delete("/{item_id}", response_model=dict)
async def delete_item(item_id: str):
    deleted = await crud.delete_item(ObjectId(item_id))
    if deleted:
        return {"message": "Item deleted successfully"}
    raise HTTPException(status_code=404, detail="Item not found")
