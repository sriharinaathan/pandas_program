#Pandas Assignment
import pandas as pd
a = pd.Series([100,200,300,400])
print(a)
print(type(a))
#using indexing access the element 300 from the series a
print(a[2])
#what are the values of index for series a 
print(a.index)
#change the index to [c,a,b,d]
a = pd.Series([100,200,300,400],index = ('c','a','b','d'))
print(a)

#Access the value in the series with index 'd' 
print(a['d'])

#sort values wrt to the index and print it 
print(a.sort_values(ascending = False))  
a = pd.Series([100,200,300,400])
print(a.sort_values())
#create a new pandas series b having index as e,f,a values 800,450,100
b = pd.Series([800,450,100])
print(b) 
#append b series at the end of a series
c = pd.concat([a,b]).reset_index()   
print(c)   
#print a again after appending b into it 
print(a) 

#sort the values in descending order of a and print the index of the sorted series
a = pd.Series([100,200,300,400])
print(a.sort_values(ascending = False))


#DataFrame
import pandas as pd 
df = pd.DataFrame([[10,20,30],[14,28,42]])
print(df)
print(df.shape)





df = pd.DataFrame(range(1,8))
print(df.index)



#print the head and tail of the dataframe
print(df.head)
print(df.tail) 
import pandas as pd
head = pd.DataFrame([[0,0,0],[0,0,0],[0,0,0]])
tail = pd.DataFrame([[1,1,1],[1,1,1],[1,1,1]])
print(head)
print(tail)

import pandas as pd
df = pd.DataFrame([[10,20,30],[12,24,48]],columns = ["point1","point2","point3"]) 
print(df)



fruits = pd.DataFrame([["orange","mango","apple","banana","jackfruits","kiwi","green-apple"]],index = ['points']) 
print(fruits) 
import pandas as pd
df = pd.DataFrame(
    [[10,20,30],
     [20,40,10]],
    columns=["runs", "points", "wickets"]
)

fruits = pd.Series(["apple", "banana"])

fruits.index = df.index 
df["fruits"] = fruits

print(df.head()) 
print(fruits) 


#pandas concatenation
d1 = pd.DataFrame({'city':['Chandigarh','Delhi','kanpur','chennai','manali'],'temperature':[15,22,20,26,-2]})
print(d1)
print(d1.shape)


#set1 city = d1['city']
city = d1['city']
print(city)
#type of city
print(type(city))  


d2 = pd.DataFrame({'city':['Bengalurr','coimbatore','srirangam','pondicherry'],'temperature':[24,35,36,39]})
print(d2)


print(d2.shape)

d3 = pd.concat([d1,d2])
print(d3)

# Select cities where Temperature <= 20
result = d3[d3['temperature'] <= 20] 
print(result)
# Number of cities
print("Number of cities:", len(result))    


res = len(d3[d3['temperature']>=35])
print(res)
print("Number of cities:",res)
#we need to create antoher column in d3 which contains a bookean vlaues for each city to indicate whether its a union territory or not
 
"""
# Function to check Union Territory
def is_ut(city):
    return city.lower() in ["chandigarh", "delhi", "pondicherry"]
# Create new column
d3["is_ut"] = d3["city"].apply(is_ut)
print(d3)
"""

# Function to convert Celsius to Fahrenheit
def c_to_f(temp):
    return (temp * 9/5) + 32
# Check the function
print(c_to_f(10))

print(c_to_f(10))

d3["temp_farenhiet"] = d3["temperature"].apply(c_to_f)

print(d3)


# Function to convert Celsius to Fahrenheit
def c_to_f(temp):
    return (temp * 9/5) + 32
# Check function
print(c_to_f(10))
# Apply function to create new column
d3["temp_farenhiet"] = d3["temperature"].apply(c_to_f)
print(d3)
def is_ut(city):
    return city.lower() in ["chandigarh", "delhi", "pondicherry"]
d3["is_ut"] = d3["city"].apply(is_ut)
print(d3)


import pandas as pd

data = {
    "Department": ["CSE", "ECE", "CSE", "EEE", "ECE"],
    "Marks": [80, 75, 90, 85, 70],
    "Students": [40, 35, 45, 30, 38]
}
df = pd.DataFrame(data)
print(df)
print(df.groupby("Department")["Marks"].sum())
print(df.groupby("Department")["Marks"].sum())
print(df.groupby("Department")["Marks"].count())
print(df.groupby("Department")["Marks"].agg(["min", "max"]))
print(df.groupby(["Department", "Students"])["Marks"].mean())
print(df.groupby(["Department", "Students"])["Marks"].agg(["min", "max"])) 

#create the data range 
import pandas as pd
a = pd.date_range(start="2020-01-01", end="2021-04-01")
#print a 
print(a)
#length of a
print(len(a))
#print type
print(type(a)) 

p = [100,200,330,400]
print(p.index(200)) 
