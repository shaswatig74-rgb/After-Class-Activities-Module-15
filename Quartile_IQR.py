import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('Bestsellers with categories.csv')
df.info()

# Checking if any null values are present
print(df.isnull().sum())

# Finding the value that divides 10% of the feature Price
price_10 = np.quantile(df['Price'], 0.1)
print('The value the divides the dataset by 10% is:', price_10)

# Finding Q1, Q2, Q3, and IQR for feature Price
price_q1 = np.quantile(df['Price'], 0.25)
price_q2 = np.quantile(df['Price'], 0.5)
price_q3 = np.quantile(df['Price'], 0.75)
price_iqr = price_q3 - price_q1

print('First quartile:', price_q1)
print('Second quartile:', price_q2)
print('Third quartile:', price_q3)
print('Interquartile Range:', price_iqr)

# Finding Q1, Q2, Q3, and IQR for feature User Rating
rating_q1 = np.quantile(df['User Rating'], 0.25)
rating_q2 = np.quantile(df['User Rating'], 0.5)
rating_q3 = np.quantile(df['User Rating'], 0.75)
rating_iqr = rating_q3 - rating_q1

print('First quartile:', rating_q1)
print('Second quartile:', rating_q2)
print('Third quarile:', rating_q3)
print('Interquartile Range:', rating_iqr)

# Creating a boxplot for features Price and User Rating
plt.boxplot(df['Price'])
plt.title('Boxplot of the feature Price')
plt.show()

plt.boxplot(df['User Rating'])
plt.title('Boxplot of the feature User Rating')
plt.show()