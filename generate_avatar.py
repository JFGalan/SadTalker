"""
Genera imagen de avatar femenino sosteniendo móvil — vertical 9:16
Modelo: SDXL-Turbo (photorealistic, 4 pasos, sin scheduler)
"""
from diffusers import AutoPipelineForText2Image
import torch
from PIL import Image

print("Cargando modelo SDXL-Turbo...")
pipe = AutoPipelineForText2Image.from_pretrained(
    "stabilityai/sdxl-turbo",
    torch_dtype=torch.float16,
    variant="fp16"
)
pipe = pipe.to("cuda")
print("Modelo listo.")

prompt = (
    "photorealistic portrait of a young spanish woman, 26 years old, "
    "holding a smartphone with screen facing camera, "
    "warm smile, looking at camera, lifestyle photography, "
    "soft natural indoor lighting, bokeh background, "
    "upper body shot, vertical composition, "
    "professional photo, Canon EOS, 85mm lens, "
    "high resolution, detailed skin, natural makeup"
)

negative = (
    "blurry, low quality, cartoon, illustration, anime, "
    "deformed face, extra fingers, watermark, text, "
    "nsfw, ugly, bad anatomy"
)

print("Generando imagen...")
image = pipe(
    prompt=prompt,
    negative_prompt=negative,
    num_inference_steps=4,
    guidance_scale=0.0,
    width=768,
    height=1024,
).images[0]

out = "C:/duix_avatar_data/avatar_source.png"
image.save(out)
print(f"Guardado: {out}")
