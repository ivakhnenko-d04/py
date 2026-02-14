import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import seaborn as sns
import statsmodels.api as sm

pd.set_option('display.max_colwidth', None)  # Убирает ограничение по ширине столбцов
pd.set_option('display.width', None)  # Убирает ограничение по ширине вывода
pd.set_option('display.max_rows', None)  # Показывает все строки без обрезки

df = pd.read_excel('ПР№5.xlsx')
print(df.to_string())

df_fillevg = df.select_dtypes(include = 'number')
mean_values = df_fillevg.mean()
print("Средние значения:")
print(mean_values)

df_fillevg.fillna(mean_values, inplace = True)
print("Данные после замены пустых значений:")
print(df_fillevg)


# Вычисляем первый и третий квартиль
Q1 = df['popularity'].quantile(0.25)
Q3 = df['popularity'].quantile(0.75)
IQR = Q3 - Q1

# Определяем границы для выбросов
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Удаляем выбросы
df_cleaned = df[(df['popularity'] >= lower_bound) & (df['popularity'] <= upper_bound)]

print("\nДанные после удаления выбросов:")
print(df_cleaned)
print(f"Нижняя граница: {lower_bound}, Верхняя граница: {upper_bound}")

outlier_values = df['popularity'][(df['popularity'] < lower_bound) | (df['popularity'] > upper_bound)]
print("Значения выбросов:", outlier_values.tolist())

popularity_data = df_cleaned['popularity'].dropna()
print("Максимальное значение после удаления выбросов:", popularity_data.max())

count = df_cleaned.count()
print(f'\nКоличество данных после очистки выбросов:\n {count}')

print("\nСтатистика по переменной 'popularity':")

print(f"Среднее значение: {popularity_data.mean():.4f}")
print(f"Медиана: {popularity_data.median():.4f}")
print(f"Мода: {popularity_data.mode().iloc[0] if not popularity_data.mode().empty else 'Нет моды'}")
print(f"Дисперсия: {popularity_data.var():.4f}")
print(f"Стандартное отклонение: {popularity_data.std():.4f}")
print(f"Корреляция (с самой собой): {popularity_data.corr(popularity_data):.4f}")
# Выбираем числовые переменные для анализа
numeric_cols = ['acousticness', 'danceability', 'duration_ms', 'energy',
               'instrumentalness', 'liveness', 'loudness', 'speechiness',
               'tempo', 'valence']
# Создаем матрицу корреляций
# corr_matrix = df[numeric_cols + ['popularity']].corr(method='pearson')

# Визуализация матрицы корреляций
# plt.figure(figsize=(12, 8))
# sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, fmt=".2f")
# plt.title('Матрица корреляций Пирсона')
# plt.show()

# Корреляция Спирмена (для нелинейных зависимостей)
# spearman_corr = df[numeric_cols + ['popularity']].corr(method='spearman')
# plt.figure(figsize=(12, 8))
# sns.heatmap(spearman_corr, annot=True, cmap='coolwarm', center=0, fmt=".2f")
# plt.title('Матрица корреляций Спирмена')
# plt.show()
# x = df_cleaned['energy']
# y = df_cleaned['popularity']
#
# plt.figure(figsize=(10, 6))
# plt.scatter(x, y, color='pink', alpha=0.6)

# features = ['popularity']
#
# # Построение гистограмм
# plt.figure(figsize=(15, 12))
# for i, col in enumerate(features):
#     plt.subplot(3, 3, i + 1)
#     sns.histplot(df[col], kde=True, bins=20, color='skyblue')
#     plt.title(f'Распределение: {col}')
#     plt.xlabel(col)
#     plt.ylabel('Частота')
# plt.tight_layout()
# plt.show()
#
# # Построение диаграмм рассеяния с целевой переменной
# target = 'popularity'
# plt.figure(figsize=(15, 10))
# for i, col in enumerate(features[:-1]):  # кроме popularity
#     plt.subplot(2, 3, i + 1)
#     sns.scatterplot(x=df[col], y=df[target])
#     plt.title(f'{col} vs {target}')
#     plt.xlabel(col)
#     plt.ylabel(target)
# plt.tight_layout()
# plt.show()


#Построение Кумулятивной функции распределения (CDF)
# df_sorted = np.sort(popularity_data)
# cdf = np.arange(1, len(df_sorted) + 1) / len(df_sorted)
# plt.figure(figsize=(8, 5))
# plt.plot(df_sorted, cdf, marker='.', linestyle='none')
# plt.title('Кумулятивная функция распределения (CDF)')
# plt.xlabel('Значение')
# plt.ylabel('CDF')
# plt.grid(True)
# plt.show()


# Построение Boxplot для выявления выбросов и асимметрии
# plt.figure(figsize=(8, 5))
# plt.boxplot(popularity_data, vert=False, patch_artist=True, boxprops=dict(facecolor='lightblue'))
# plt.title('Ящик с усами(Boxplot)')
# plt.xlabel('Значение')
# plt.grid(True)
# plt.show()
#
popularity_transformed, lambda_val = stats.boxcox(popularity_data)

shapiro_test = stats.shapiro(popularity_transformed)
print(f"Статистика теста Шапиро-Уилка: {shapiro_test.statistic:.7f}")
print(f"P-значение: {shapiro_test.pvalue:.7f}")
print("Распределение не является нормальным (p < 0.05)")
print("Нет оснований отвергнуть гипотезу о нормальности (p >= 0.05)")

# Тест Колмогорова-Смирнова для проверки нормальности
ks_test = stats.kstest(popularity_data, 'norm', args=(np.mean(popularity_data), np.std(popularity_data)))
print(f"Статистика теста Колмогорова-Смирнова: {ks_test.statistic:.5f}")
print(f"P-значение: {ks_test.pvalue:.5f}")
if ks_test.pvalue < 0.05:
    print("Распределение статистически отличается от нормального (р < 0.05)")
else:
    print("Нет оснований отвергнуть гипотезу о нормальном распределении (р >= 0.05)")
print()

shape, loc, scale = stats.lognorm.fit(popularity_data, floc=0)
lognorm_test = stats.kstest(popularity_data, 'lognorm', args=(shape, loc, scale))
print(f"Статистика теста Колмогорова-Смирнова для логнормального распределения: {lognorm_test.statistic:.15f}")
print(f"P-значение: {lognorm_test.pvalue:.15f}")
if lognorm_test.pvalue < 0.05:
    print("Распределение отличается от логнормального (p < 0.05)")
else:
    print("Нет оснований отвергнуть гипотезу о логнормальном распределении (р >= 0.05)")

    # Пример: сравнение popularity для разных режимов (mode: Major/Minor)
    major = df[df['mode'] == 'Major']['popularity']
    minor = df[df['mode'] == 'Minor']['popularity']

    # Независимый t-тест
    t_stat, p_value = stats.ttest_ind(major, minor, equal_var=False)
    print(f"\nНезависимый t-тест :")
    print(f"t-статистика = {t_stat:.3f}, p-value = {p_value:.4f}")

    if p_value < 0.05:
        print("Есть статистически значимые различия в средних значениях popularity")
    else:
        print("Нет статистически значимых различий в средних значениях popularity")

    # F-тест для сравнения дисперсий
    f_stat = np.var(major, ddof=1) / np.var(minor, ddof=1)
    df1 = len(major) - 1
    df2 = len(minor) - 1
    p_value_f = 2 * min(stats.f.cdf(f_stat, df1, df2), 1 - stats.f.cdf(f_stat, df1, df2))
    print(f"\nF-тест для сравнения дисперсий:")
    print(f"F-статистика = {f_stat:.3f}, p-value = {p_value_f:.4f}")



# Определение независимых (X) и зависимой (Y) переменных
X = df_cleaned[["acousticness", "danceability", "duration_ms", "energy",
               "instrumentalness", "liveness", "loudness", "speechiness",
               "tempo", "valence"]]
Y = df_cleaned["popularity"]

# Добавление константы к независимым переменным
X = sm.add_constant(X)

# МНК регрессия
model = sm.OLS(Y, X).fit()
print(model.summary())

# Получение предсказанных значений
Y_pred_ols = model.predict(X)  # Предсказанные значения
Y_pp = Y  # Реальные значения (Y)

# Графики для МНК регрессии
# Первый график: точки
plt.figure(figsize=(10, 6))
plt.plot(Y_pp, label="Реальные значения", marker="o", linestyle='None')
plt.plot(Y_pred_ols, label="МНК (OLS)", marker="s", linestyle='None')
plt.title("OLS: Реальные vs Предсказанные значения (точки)")
plt.xlabel("Наблюдение")
plt.ylabel("Popularity")
plt.legend()
plt.grid(True)
plt.show()

# Второй график: линии
plt.figure(figsize=(10, 6))
plt.plot(Y_pp, label="Реальные значения", marker="o", linewidth=2)
plt.plot(Y_pred_ols, label="МНК (OLS)", linestyle='--', linewidth=2)
plt.title("OLS: Реальные vs Предсказанные значения (линии)")
plt.xlabel("Наблюдение")
plt.ylabel("Popularity")
plt.legend()
plt.grid(True)
plt.show()

# Третий график: остатки
plt.figure(figsize=(10, 6))
plt.plot(Y_pp - Y_pred_ols, label="Остатки OLS", marker="o", linestyle='None')
plt.title("OLS: Остатки модели")
plt.xlabel("Наблюдение")
plt.ylabel("Ошибка (факт - прогноз)")
plt.axhline(y=0, color="black", linestyle='--')
plt.legend()
plt.grid(True)
plt.show()

# Реализация градиентного спуска
alpha = 1e-8  # Уменьшенный learning rate для стабильности
n_iter = 1000
m = len(Y)

X_np = X.values.astype(float)
Y_np = Y.values.astype(float)

theta = np.zeros(X_np.shape[1])

for i in range(n_iter):
    gradients = - (2/m) * X_np.T.dot(Y_np - X_np.dot(theta))
    theta -= alpha * gradients

print("\nОцененные коэффициенты (градиентный спуск):", theta)
y_pred_gd = X_np.dot(theta)

# Графики для градиентного спуска
plt.figure(figsize=(10, 6))
plt.plot(Y_np, label="Реальные значения", marker='o', linestyle='None')
plt.plot(y_pred_gd, label="Градиентный спуск", marker='x', linestyle='None')
plt.title("GD: Реальные vs Предсказанные значения (точки)")
plt.xlabel("Наблюдение")
plt.ylabel("Popularity")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(Y_np, label="Реальные значения", marker='o', linewidth=2)
plt.plot(y_pred_gd, label="Градиентный спуск", linestyle='-', linewidth=2, alpha=0.8)
plt.title("GD: Реальные vs Предсказанные значения (линии)")
plt.xlabel("Наблюдение")
plt.ylabel("Popularity")
plt.legend()
plt.grid(True)
plt.show()

plt.figure(figsize=(10, 6))
plt.plot(Y_np - y_pred_gd, label="Остатки GD", marker='x')
plt.title("GD: Остатки модели")
plt.xlabel("Наблюдение")
plt.ylabel("Ошибка (факт - прогноз)")
plt.axhline(y=0, color="black", linestyle='--')
plt.legend()
plt.grid(True)
plt.show()

# Гистограмма с KDE (оценка плотности)
plt.figure(figsize=(12, 6))
sns.histplot(popularity_data, kde=True, bins=20, color='skyblue', stat='density')
plt.title('Гистограмма и оценка плотности распределения (PDF) для popularity')
plt.xlabel('Popularity')
plt.ylabel('Плотность вероятности')
plt.grid(True)
plt.show()

# Кумулятивная функция распределения (CDF)
plt.figure(figsize=(12, 6))
df_sorted = np.sort(popularity_data)
cdf = np.arange(1, len(df_sorted) + 1) / len(df_sorted)
plt.plot(df_sorted, cdf, marker='.', linestyle='none', label='Эмпирическая CDF')

# Теоретическая CDF для нормального распределения
mean, std = popularity_data.mean(), popularity_data.std()
theoretical = np.linspace(df_sorted.min(), df_sorted.max(), 100)
plt.plot(theoretical, stats.norm.cdf(theoretical, mean, std),
         label='Теоретическая CDF (норм. распр.)', color='red')

plt.title('Кумулятивная функция распределения (CDF) для popularity')
plt.xlabel('Popularity')
plt.ylabel('CDF')
plt.legend()
plt.grid(True)
plt.show()

# Q-Q plot для проверки нормальности
plt.figure(figsize=(12, 6))
stats.probplot(popularity_data, dist="norm", plot=plt)
plt.title('Q-Q график для проверки нормальности распределения')
plt.grid(True)
plt.show()

# 1. Подготовка данных для критерия хи-квадрат
# Разбиваем данные на интервалы (бины)
observed_freq, bins = np.histogram(popularity_data, bins='auto')

# Параметры нормального распределения (по данным)
mean, std = popularity_data.mean(), popularity_data.std()

# Ожидаемые частоты для каждого бина
cdf_values = stats.norm.cdf(bins, mean, std)
expected_freq = []
for i in range(len(cdf_values)-1):
    expected_freq.append((cdf_values[i+1] - cdf_values[i]) * len(popularity_data))
expected_freq = np.array(expected_freq)

# Объединение интервалов, где ожидаемая частота < 5 (требование критерия хи-квадрат)
observed_combined = []
expected_combined = []
for i in range(len(expected_freq)):
    if expected_freq[i] < 5:
        if i == len(expected_freq)-1:  # Если последний интервал
            observed_combined[-1] += observed_freq[i]
            expected_combined[-1] += expected_freq[i]
        else:
            # Объединяем с следующим интервалом
            observed_freq[i+1] += observed_freq[i]
            expected_freq[i+1] += expected_freq[i]
    else:
        observed_combined.append(observed_freq[i])
        expected_combined.append(expected_freq[i])

observed_combined = np.array(observed_combined)
expected_combined = np.array(expected_combined)

# 2. Проверка гипотезы с помощью критерия хи-квадрат
chi2_stat, p_value = stats.chisquare(observed_combined, f_exp=expected_combined, ddof=2)  # ddof=2 (оценка mean и std)

print(f"Статистика хи-квадрат: {chi2_stat:.4f}")
print(f"P-значение: {p_value:.4f}")

if p_value < 0.05:
    print("Отвергаем нулевую гипотезу: распределение НЕ соответствует нормальному")
else:
    print("Нет оснований отвергать нулевую гипотезу: распределение соответствует нормальному")