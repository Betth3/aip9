from PIL import Image, ImageDraw, ImageFont
import os

output_dir = "watermarked_images"
os.makedirs(output_dir, exist_ok=True)

font = ImageFont.truetype("arial.ttf", 40)

for i in range(1, 6):
    img = Image.open(f"{i}.jpg").convert("RGBA")
    # Создаём прозрачный слой
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    # Рисуем водяной знак
    draw.text((10, img.height - 70), "© My photo", fill=(255, 255, 255, 120), font=font)
    # Накладываем на изображение
    result = Image.alpha_composite(img, layer)
    result = result.convert("RGB")
    result.save(f"watermarked_images/{i}_watermarked.jpg")
print("Готово! На выбранных изображениях теперь стоит водяной знак")
