import pandas as pd

data ={
    "names":["akhil","meera","rahul","arun"],
    "age":[25,28,30,31],
    "dept":["it","hr","testing","hr"],
    "salary":[10000,20000,17500,25000]
}
result = pd.DataFrame(data)
#print(result)
print(result.head())#return  first few elements from DataFrame
print(result.tail())#return last few elements from DataFrame
print(result.shape)#

result.columns =["Name","age","Dept","Salary"]
print(result)

result["Place"]=["kochi","tvm","ktm","mumbai"]
print(result)
print(result.describe())# return the statstical summary of the dataframe colums contains the numerical values
print(result.sort_values(by="age",ascending=False))

#print(df.columns)
# print(df.sample)
#print(df.types)