import pandas as pd
import numpy as np
from scipy.stats import mode, skew, kurtosis, hmean


df = pd.read_excel('ПР №3-4. Выборка.xlsx')

mean_value =df["Пробег"].mean()
print(f"Средняя арифметическая:{mean_value}")

# # Взвешенная средняя
# weighted_mean = (df["Цена"]*df["Количество_владельцев"]).sum() / df["Количество_владельцев"].sum()
# #print ("Взвешенная средняя:", weighted_mean)
#
# # Гармоническое среднее
# harmonic_mean_value = hmean(df["Объем_двигателя"])
# # Взвешенная средняя
# #print ("Гармоническое среднее:", harmonic_mean_value)
#
# # Медиана
# median_value = df["Объем_двигателя"].median()
# #print ("Медиана:", median_value)
#
# # Мода
# mode_value = mode(df["Год"], keepdims=True).mode[0]
# #print("Мода:", mode_value)
#
# # Перцентиль 90%
# percentile_90 = np.percentile(df["Объем_двигателя"], 90)
# #print("90-й перцентиль:", percentile_90)
#
# # Квартильный размах
# iqr_value = df["Объем_двигателя"].quantile(0.75) - df["Объем_двигателя"].quantile(0.25)
# #print("Квартильный размах (IQR):", iqr_value)
#
# # Коэффициент асимметрии
# skewness_value = skew(df["Цена"], nan_policy= 'omit')
# #print ("Коэффициент асимметрии:", skewness_value)
#
# #Эксцесс
# kurtosis_value = kurtosis(df["Цена"], nan_policy = 'omit', bias=False)
# #print ("Эксцесс:", kurtosis_value)
#


#ЧАСТЬ 2




numeric_data = df.select_dtypes(include=np.number)
#математическое ожидание
mean_values = numeric_data.mean()
#print(mean_values)

#среднее квадратичное отклонение
std_dev_values = numeric_data.std(ddof=1)
#print(std_dev_values)

# дисперсия
variance_values = numeric_data.var(ddof=1)
#print(variance_values)

# ковариация
covariance_values = numeric_data.cov(ddof=1)
#print(covariance_values)

