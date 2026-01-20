from fastapi import FastAPI, HTTPException
from grpc_client import get_user_info

app = FastAPI()

@app.get("/user/{user_id}")
def read_user(user_id: int):
    user_info = get_user_info(user_id)

    if "error" in user_info:
        raise HTTPException(status_code=404, detail=user_info["error"])
    
    return user_info

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)