from PIL import Image, ImageFilter
import os

output_dir = "filtered_images"
os.makedirs(output_dir, exist_ok=True)

for i in range(1, 6):
    img = Image.open(f"{i}.jpg")
    filtered = img.filter(ImageFilter.CONTOUR)
    filtered.save(f"filtered_images/{i}_filtered.jpg")
print("Папка с отфильтрованными изображениями создана")
