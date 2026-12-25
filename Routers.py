from fastapi import APIRouter

router = APIRouter()

@router.get("/items/", tags=["items"])
async def read_items():
return [{"name": "Item 1"}, {"name": "Item 2"}]

@router.get("/items/{item_id}", tags=["items"])
async def read_item(item_id: int):
return {"item_id": item_id, "name": f"Item {item_id}"}
