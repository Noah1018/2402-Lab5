import pandas as pd
import datetime as dt

# Load the dataset
data = pd.read_csv('employee_dataset.csv')
df = pd.DataFrame(data)

#Task 1 Days worked
df['Start_Date'] = pd.to_datetime(df['Start_Date'])
today = pd.Timestamp(dt.datetime.today().date())
df['Days_Worked'] = (today - df['Start_Date']).dt.days


#Task 2 Bonus
df['Bonus'] = round(df['Salary'] * (0.01 * df['Performance']) * (1 + (df['Days_Worked'] / 365)))

#Task 3 sort and report
df = df.sort_values(by='Bonus', ascending=False)
print(df.loc[df['Bonus'].idxmin()][['Name', 'Bonus']])
print(df.loc[df['Bonus'].idxmax()][['Name', 'Bonus']])

#task 4 Remove Lowest
df = df.drop(df['Bonus'].idxmin())

#Task 5 input missing values
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
df['Performance'] = df['Performance'].fillna(df['Performance'].mean())
print("Filled missing Age with mean, assumes age distribution is roughly normal.")
print("Filled missing Salary with mean, reasonable if salary variation is not extreme.")
print("Filled missing Performance with mean, assumes the person is performing ok.")


#calculate bonus again after filling missing values
df['Bonus'] = round(df['Salary'] * (0.01 * df['Performance']) * (1 + (df['Days_Worked'] / 365)))

print(df[['Name', 'Days_Worked', 'Bonus']])
