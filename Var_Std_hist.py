import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('Bestsellers with categories.csv')
df.info()

# Checking any null values
print(df.isnull().sum())

# Finding variance and standard deviation of feature User Rating   
var_user_rating = np.var(df['User Rating'])
print('Variance of User Rating -', var_user_rating)

std_user_rating = np.std(df['User Rating'])
print('Standard Deviation of User Rating -', std_user_rating)

# Finding variance and standard deviation of feature Price
var_price = np.var(df['Price'])
print('Variance of Price -', var_price)

std_price = np.std(df['Price'])
print('Standard Deviation of Price -', std_price)

# Checking distribution of User Rating through histogram
plt.hist(df['User Rating'], color='red', edgecolor='blue')
bins1 = np.arange(1,11)
plt.title('Histogram of feature User Rating')
plt.xlabel('User Rating')
plt.ylabel('Count')
plt.show()

# Checking the distribution of Price through histogram
plt.hist(df['Price'], color='yellow', edgecolor='green')
bins2 = np.arange(2,22,2)
plt.title('Histogram of feature Price')
plt.xlabel('Price')
plt.ylabel('Frequency')
plt.show()