from fastapi import FastAPI
from pydantic import BaseModel
from image_generator import generate_image

app = FastAPI()

class Prompt(BaseModel):
    prompt: str

@app.post("/generate")
def gen_image(data: Prompt):
    file_path = generate_image(data.prompt)
    return {"image_path": file_path}
