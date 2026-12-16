import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler

df = pd.read_csv('Bestsellers with categories.csv')
df.info()

# Checking if any null values present in the dataset
print(df.isnull().sum())

# Finding frquency of categories for feature Genre
print('Frequency of categories for feature Genre -', df['Genre'].value_counts())

# Finding mean value of feature Genre
categories = ['Non Fiction', 'Fiction']
df['genre_num'] = pd.Categorical(df['Genre'], categories, ordered=True)
median_value = np.median(df['genre_num'].cat.codes)
median_text = categories[int(median_value)]
print('Median Value of feature Genre -', median_text)

# Creating a bar chart and pire chart for feature Genre
sns.countplot(df['Genre'], order=df['Genre'].value_counts().index, palette='mako')
plt.show()

df['Genre'].value_counts().plot(kind='pie', autopct='%.2f')
plt.show()

# Creating a new data frame that contains only numerical features and checking the spread of its features using a boxplot
df = df.select_dtypes(include='number')
sns.boxplot(data=df, color='red')
plt.show()

# Tranforming data using Normalisation or Standardisation

scaler1 = MinMaxScaler()
normalised_data = scaler1.fit_transform(df)

scaler2 = StandardScaler()
standardised_data = scaler2.fit_transform(df)
