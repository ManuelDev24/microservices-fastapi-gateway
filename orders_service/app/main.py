from fastapi import FastAPI
import httpx

app = FastAPI()

@app.get("/orders/{user_id}")
async def get_orders(user_id: int):
    async with httpx.AsyncClient() as client:
        user_response = await client.get(
            f"http://users_service:8000/users/{user_id}"
        )
        user_data = user_response.json()

    return {
        "order_id": 123,
        "user": user_data,
        "items": ["Keyboard", "Mouse"]
    }
    
@app.get("/health")
def health():
    return {"status": "orders ok"}