from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Define the request body model
class FileMoveRequest(BaseModel):
    source_file: str
    dest_path: str

# Define your actual function
def move_file(source_file: str, dest_path: str):
    # Example logic — replace with real implementation
    return f"Moved {source_file} to {dest_path}"

# POST endpoint
@app.post("/move-file")
async def handle_move_file(request: FileMoveRequest):
    try:
        result = move_file(request.source_file, request.dest_path)
        return {"status": "success", "message": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
