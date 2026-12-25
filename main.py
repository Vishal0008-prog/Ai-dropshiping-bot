
FastAPI main.py FastAPI main.py example

from fastapi import FastAPI app = FastAPI() @app.get("/") def read_root(): return {"message": "Hello World"}
FastAPI Router main.py from fastapi import APIRouter router = APIRouter(prefix="/items", tags=["items"], responses={404: {"description": "Not found"}},) @router.get("/") async def read_items(): return [{"item_id": "Foo"}, {"item_id": "Bar"}] @router.get("/{item_id}") async def read_item(item_id: str): return {"item_id": item_id, "name": "Sample Item"}
