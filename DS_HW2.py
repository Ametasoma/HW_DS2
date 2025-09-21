import numpy as np


a = np.random.randint(1, 10, size=(5, 5))
b = np.random.randint(1, 10, size=(5, 5))

print("Масив A:\n", a)
print("Масив B:\n", b)

print("Сума елементів A:", np.sum(a))
print("Сума елементів B:", np.sum(b))

print("Різниця A - B:\n", a - b)

print("Добуток A * B:\n", a * b)

print("A ** B:\n", a ** b)



chessboard = np.zeros((8, 8), dtype=int)
chessboard[1::2, ::2] = 1  #Чергування білих клітин
chessboard[::2, 1::2] = 1

print("Шахова дошка:\n", chessboard)

print("3-й рядок:", chessboard[2])

print("5-й стовпець:", chessboard[:, 4])

print("3x3 з лівого верхнього кута:\n", chessboard[0:3, 0:3])



from PIL import Image
import numpy as np


img_array = np.random.randint(0, 256, size=(100, 100, 3), dtype=np.uint8)


img = Image.fromarray(img_array)


img_array = np.array(img)


print("Розмір зображення:", img_array.shape)
print("Тип даних:", img_array.dtype)


r = img_array[:, :, 0]
g = img_array[:, :, 1]
b = img_array[:, :, 2]

print("R: середнє =", np.mean(r), "мін =", np.min(r), "макс =", np.max(r))
print("G: середнє =", np.mean(g), "мін =", np.min(g), "макс =", np.max(g))
print("B: середнє =", np.mean(b), "мін =", np.min(b), "макс =", np.max(b))

total_intensity = np.sum(img_array)
print("Загальна інтенсивність пікселів:", total_intensity)

img_norm = img_array / 255.0
print("Нормалізоване зображення(перші пікселі):", img_norm[:5, :5])