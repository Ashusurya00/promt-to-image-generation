from diffusers import StableDiffusionPipeline
import torch

model_id = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(model_id, torch_dtype=torch.float16)
pipe.to("cuda")  # If no GPU, change to "cpu"

def generate_image(prompt):
    image = pipe(prompt).images[0]
    filename = "output.png"
    image.save(filename)
    return filename
