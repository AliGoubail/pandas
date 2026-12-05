import pandas as pd

df = pd.read_csv(r"H:\WEB project\old design\pandas\malware_dataset.csv")

print(df.to_string()) 
print("--------------")


print(df.head(1))
print("--------------")

print(df.tail(1))
print("--------------")

print(df.info()) 
print("--------------")


df = pd.read_json(r"H:\WEB project\old design\pandas\data.json")

print(df.to_string()) 