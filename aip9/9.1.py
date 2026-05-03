from PIL import Image

img = Image.open("castle.jfif")
img.show()

print(f"Размер: {img.size}")
print(f"Формат: {img.format}")
print(f"Цветовая модель: {img.mode}")
