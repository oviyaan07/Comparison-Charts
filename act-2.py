import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv('FuelConsumption.csv')

print(data.head(10))

print(data.isnull().any())

df_grouped=(data.groupby('VEHICLECLASS').mean(numeric_only=True))
print(df_grouped.head(10))

x=np.arange(0,len(df_grouped.index))

plt.bar(x, df_grouped['FUELCONSUMPTION_HWY'], color='green')
plt.xlabel('Vehicle Class')
plt.ylabel('Average Fuel Consumption (Highway)')
plt.title('Average Fuel Consumption by Vehicle Class')
plt.show()

plt.bar(x, df_grouped['FUELCONSUMPTION_CITY'], color='green', bottom=df_grouped['FUELCONSUMPTION_HWY'])
plt.xlabel('Vehicle Class')
plt.ylabel('Average Fuel Consumption (City + Highway)')
plt.title('Average Fuel Consumption by Vehicle Class (Stacked)')
plt.show()