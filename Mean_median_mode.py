import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statistics as stats

df = pd.read_csv('Bestsellers with categories.csv')
df.info()

# Checking the quantitative and categorical features of the given dataset
print(df.dtypes)

# Checking if any null values are present in the dataset
print(df.isnull().sum())

# Finding mean,median,mode values of feature User Rating
mean_user_rating = np.mean(df['User Rating'])
print("Mean User Rating is:", mean_user_rating)

median_user_rating = np.median(df['User Rating'])
print("Median User Rating is:", median_user_rating)

mode_user_rating = stats.mode(df['User Rating'])
print("Mode User Rating is:", mode_user_rating)

# Finding the mean, median, mode of feature Price
mean_price = np.mean(df['Price'])
print("Mean price is:", mean_price)

median_price = np.median(df['Price'])
print("Median price is:", median_price)

mode_price = stats.mode(df['Price'])
print("Mode Price is:", mode_price)

# Finding the mean, median, mode of feature Reviews
mean_reviews = np.mean(df['Reviews'])
print("Mean Reviews is:", mean_reviews)

median_reviews = np.median(df['Reviews'])
print("Median Reviews is:", median_reviews)

mode_reviews = stats.mode(df['Reviews'])
print("Mode Reviews is:", mode_reviews)

