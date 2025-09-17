from pydantic import BaseModel
from typing import Optional
from datetime import date

class InventoryItem(BaseModel):
    item: str
    quantity: int
    expiry_date: Optional[date] = None