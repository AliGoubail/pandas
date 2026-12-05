import pandas as pd
data = {
  "name": ["hossam","maged", "ali"],
  "age": [50, 40, 45]
}

#load data into a DataFrame object:
df = pd.DataFrame(data ,index = ["employee1", "employee2", "employee3"])

print(df) 
print(df.iloc[0])
print(df.iloc[[0, 1]])
print(df.loc["employee2"])



