import pandas as pd
from datetime import datetime
# extracting data from a CSV file
#credit score less than 300 need to find
data_path="C:\\Users\\babus\\OneDrive\\Documents\\AIRFLOW\\DATA\\loan_prediction_dataset.csv"
data = pd.read_csv(data_path)
print(data.head())
print(data.info())
filtered_data = data[data['Credit_Score'] < 700]
print(filtered_data)
filtered_data_age= data[data['Age'] > 60]
print(filtered_data_age)
count = filtered_data_age.shape
print("Count of filtered data: {count}")
print("Count of filtered data: {count}")
