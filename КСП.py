#Задание 1.3
# def fibonacci(n):
#     fib_sequence = []
#     a, b = 0, 1
#     while len(fib_sequence) < n + 1:
#         fib_sequence.append(a)
#         a, b = b, a + b
#     return fib_sequence
#
# n = int(input())
# fib_list = fibonacci(n)
# fib_string = ' '.join(map(str, fib_list ))

# print(fib_string)
#Задание 2 для 1.3
# def get_letter(string = str(input()).lower(), letter = str(input()).lower()) -> int:
#     if letter in string:
#         print(string.count(letter))
#     else:
#         print(len(string))
# get_letter()


#Задание для защиты
# def calculate_total(categories, quantities, prices):
#     # Общая стоимость товаров
#     total_price = sum(quantities[i] * prices[i] for i in range(categories))
#     print(f"Сумма товаров без скидки: {total_price:.0f}")
#
#     # Функция для расчета скидки
#     def calculate_disc(total_price):
#         if total_price > 5000:
#             return 0.2
#         if total_price > 1000:
#             return 0.05
#         return 0.0
#     disc = calculate_disc(total_price)#размер скидки
#     disc_price = total_price * (1 - disc)#применяем скидку
#     print(f"Сумма товаров со скидкой: {disc_price:.0f}")
#
#     # Функция для расчета стоимости доставки
#     def calculate_deliv(total):
#         if total > 15000:
#             return 0
#         if total > 5000:
#             return 2000
#         return 5000
#     deliv_price = calculate_deliv(disc_price)#сумма доставки
#     print(f"Сумма доставки: {deliv_price:.0f}")
#
#     # Расчет стоимости доставки
#     deliv = calculate_deliv(disc_price)
#     final_total = disc_price + deliv#общаяя сумма с учетом доставки
#     print(f"Общая сумма с учетом скидки и доставки: {final_total:.0f}")
#
#     # Среднеарифметическое всех товаров
#     total_items = sum(quantities) #считаем общее количсетво товаров
#     average_price = total_price / total_items if total_items == 0 else 0
#     print(f"Среднеарифметическое всех товаров: {average_price:.0f}")
#
# calculate_total(3, [34, 7, 2], [400, 500, 600])

# import pandas as pd
# import numpy as np
# df = pd.read_excel("ПР №6-7 Выборка.xlsx",header=0,skiprows=[1])
# print(df.iloc[3])
# print(df.iloc[:, 1])
# print(df.iloc[2:6])
#
# n = np.random.choice([i for i in range(3, 8, 2)]) #создание рандомного нечетного числа
# m = np.random.randint(0, 10, size=(n, n))
#
# for i in range(n):
#     m[i, i] = 1 # первая диагональ
#     m[i, n - i - 1] = 1 #вторая диагональ
#     m[n // 2, i] = 1 # горизонтальная строка
#     m[i, n // 2] = 1 # вертикальная строка
#
# print(m)
#
# sum = 0
#
# for i in range(n):
#     for j in range(n):
#         sum += m[i][j]
#
# average = sum / (n*n)
#
# count = 0
# for i in range(n):
#     for j in range(n):
#         if m[i][j] > average:
#             count += 1
#
# print(average)
# print(count)



import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler
from scipy.interpolate import make_interp_spline

# Загружаем таблицы
xls = pd.ExcelFile("Выборка КСП.xlsx")

df1_raw = xls.parse('Лист1', header=None)
df2_raw = xls.parse('Лист2', header=None)
df3_raw = xls.parse('Лист3', header=None)

# Создаём таблицы
df1 = pd.DataFrame()
df1["E"] = df1_raw.iloc[1, 1:].astype(float)
df1["I"] = df1_raw.iloc[0, 1:].astype(float)

df2 = pd.DataFrame()
df2["E"] = df2_raw.iloc[1, 1:].astype(float)
df2["U"] = df2_raw.iloc[0, 1:].astype(float)

df3 = pd.DataFrame()
df3["E"] = df3_raw.iloc[1, 1:].astype(float)
df3["I/U"] = df3_raw.iloc[0, 1:].astype(float)

# Выводим таблицы
print("Лист1 (I и E):")
print(df1)
print("\nЛист2 (U и E):")
print(df2)
print("\nЛист3 (I/U и E):")
print(df3)

# Функция погрешности
def calc_error(series):
    return np.abs(series - series.mean()) / series.std()

# Добавляем погрешности
df1["I_error"] = calc_error(df1["I"])
df1["E_error"] = calc_error(df1["E"])

df2["U_error"] = calc_error(df2["U"])
df2["E_error"] = calc_error(df2["E"])

df3["I/U_error"] = calc_error(df3["I/U"])
df3["E_error"] = calc_error(df3["E"])

# Вывод погрешностей
print("\nПогрешности Лист1:")
print(df1[["I", "I_error", "E", "E_error"]])

print("\nПогрешности Лист2:")
print(df2[["U", "U_error", "E", "E_error"]])

print("\nПогрешности Лист3:")
print(df3[["I/U", "I/U_error", "E", "E_error"]])

# Обучение модели
model = LinearRegression()
X = df3["I/U"].values.reshape(-1, 1)
y = df3["E"].values
model.fit(X, y)

# Прогноз
next_x = np.linspace(X[-1], X[-1] + 0.5, 2).reshape(-1, 1)
predicted_y = model.predict(next_x)

# Вывод прогноза
print("\nПрогноз:")
for i in range(len(next_x)):
    print("Точка", i + 1, "I/U =", round(next_x[i][0], 4), "E =", round(predicted_y[i], 4))

# Объединение данных
predicted_df = pd.DataFrame()
predicted_df["I/U"] = next_x.flatten()
predicted_df["E"] = predicted_y

merged = pd.concat([df3, predicted_df], ignore_index=True)

# График I и E / U и E
plt.figure(figsize=(12, 6))

x_smooth = np.linspace(df1["I"].min(), df1["I"].max(), 300)
spl = make_interp_spline(df1["I"], df1["E"], k=3)
y_smooth = spl(x_smooth)
plt.plot(x_smooth, y_smooth, label="E от I", color="blue")
plt.scatter(df1["I"], df1["E"], color="blue")

x_smooth = np.linspace(df2["U"].min(), df2["U"].max(), 300)
spl = make_interp_spline(df2["U"], df2["E"], k=3)
y_smooth = spl(x_smooth)
plt.plot(x_smooth, y_smooth, label="E от U", color="orange")
plt.scatter(df2["U"], df2["E"], color="orange")

plt.xlabel("I и U")
plt.ylabel("E")
plt.title("Графики E от I и от U")
plt.grid(True)
plt.legend()
plt.show()

# График I/U и E с прогнозом
plt.figure(figsize=(12, 6))

x_smooth = np.linspace(df3["I/U"].min(), df3["I/U"].max(), 300)
spl = make_interp_spline(df3["I/U"], df3["E"], k=3)
y_smooth = spl(x_smooth)
plt.plot(x_smooth, y_smooth, label="E от I/U", color="green")
plt.scatter(df3["I/U"], df3["E"], color="green")

x_pred = np.linspace(df3["I/U"].max(), next_x.flatten()[-1], 100)
y_pred = model.predict(x_pred.reshape(-1, 1))
plt.plot(x_pred, y_pred, label="Прогноз", color="red", linestyle="--")
plt.scatter(next_x, predicted_y, color="red", marker="x", s=100)

plt.xlabel("I/U")
plt.ylabel("E")
plt.title("График E от I/U с прогнозом")
plt.grid(True)
plt.legend()
plt.show()

# Нормализация
scaler = MinMaxScaler((0,8))
normalized = pd.DataFrame(scaler.fit_transform(df3[["I/U", "E"]]), columns=["I/U", "E"])

# Сравнение значений
x = np.arange(len(df3))
width = 0.35

fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(x - width / 2, df3["E"], width, label="Исходные", color="pink")
ax.bar(x + width / 2, normalized["E"], width, label="Нормализованные", color="black")

ax.set_xlabel("Наблюдение")
ax.set_ylabel("E")
ax.set_title("Сравнение E (исходные и норм.)")
ax.legend()
ax.grid(True)
plt.tight_layout()
plt.show()

# Проверка гипотезы
corr = np.corrcoef(df3["I/U"], df3["E"])[0, 1]
print("\nКоэффициент корреляции:", round(corr, 3))

if corr > 0.95:
    print("Есть линейная зависимость.")
else:
    print("Скорее всего, связь не линейная.")







