import pandas as pd

print(pd.__version__)

data=[1,2,3]
series=pd.Series(data, index=["A","B","C"])

series.loc["C"]=200
print(series.loc["A"])
print(series.iloc[0])
print(series)




calories = {"day1": 1000, "day2": 3080, "day3": 1390}


myvar = pd.Series(calories) 
myvar.loc["day3"]+=500

print(myvar)

print(myvar[myvar>=2000])