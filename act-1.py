import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv('gapminder(2007).csv')

print(data.head(10))

print(data.info())

avg_data=data.groupby('continent').mean(numeric_only=True)
avg_data=avg_data.reset_index()
print(avg_data)

plt.bar(avg_data['continent'], avg_data['life_exp'])
plt.xlabel('Continent')
plt.ylabel('Average Life Expectancy')
plt.title('Life Expectancy by Continent')
plt.show()

plt.bar(avg_data['continent'], avg_data['gdp_cap'], color='yellow')
plt.xlabel('Continent')
plt.ylabel('Average GDP per Capita')
plt.title('GDP per Capita by Continent')
plt.show()

sns.countplot(x='continent', data=data, palette='winter')
plt.xlabel('Continent')
plt.ylabel('Count of countries')
plt.title('Country Count by Continent')
plt.show()
