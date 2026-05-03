from PIL import Image

img = Image.open("castle.jfif")
small_img = img.reduce(3)
small_img.save("small.jpeg")
print("Сохранено уменьшенное изображение: small.jpeg")

mirror_h = img.transpose(Image.FLIP_TOP_BOTTOM)
mirror_h.save("mirror_h.jpeg")
print("Сохранён горизонтальный зеркальный образ изображения: mirror_h.jpeg")

mirror_v = img.transpose(Image.FLIP_LEFT_RIGHT)
mirror_v.save("mirror_v.jpeg")
print("Сохранён вертикальный зеркальный образ изображения: mirror_v.jpeg")
