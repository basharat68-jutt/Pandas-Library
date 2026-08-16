#Key Data Structure In Pandas
#1-Series  (1 Dimensional)
#2-DataFrames  (2 Dimensional)

import pandas as pd
s = pd.Series([1,2,3,4,5], index=['a','b','c','d','e'])
print(s)
df = pd.DataFrame({"name":["jutt","bajwa","arain"],"marks":[100,23,45]})
print(df)

df = pd.read_excel("Book1.xlsx")
print(df)
print("__________first 5 lines print ho gein_________")
print(df.head())
print("__________first 5 lines print ho gein_________")
print(df.tail)
print("__________data ko describe kr rhaa_____________")
print(df.describe())
# df = pd.DataFrame({"Name":["Ali","Arslan","Awais","Anas;","Hassan"],"Marks":[50,44,68,65,45]})
# print(df)
print(df.describe())

#Data Selection
print("__________Data Selection_____________")

print(df["Name"])
print("__________Type Of Roll_No_____________")
print(type(df["Roll_No"]))
print("__________Select Name and Roll_No_____________")
print(df[["Name","Roll_No"]])
print("__________Data Of First Row_____________")
print(df.iloc[0])

df2 = pd.read_excel("Boook2.xlsx")
print(df2)

#jo value deleted hain on ki rows ko remove krdy ga
print(df2.dropna())
# print(df2.fillna())  khali rows pr NA likh fy ga

#inplace = True original DataFrame ko change kr dy ga

print("__________Column Name change into Naam_____________")
print(df.rename(columns={"Name":"naam"}))

print(df.info())

#roll no ki data type int ko float mein convert kr dia
df["Roll_No"] = df["Roll_No"].astype(int)
print(df.info())
#ab print kr k check kr rhaa hu k convert hoa hai k nhi
print(df["Roll_No"][0])

print(len(df))

#New Column Add krna
df["zero"] = [0 for i in range(len(df))]
print(df)

#add new column with values
def fx(a):
    return a * a
df["zero+1"] = df["Roll_No"] .apply(fx)
print(df)

df.to_excel("Book3.xlsx",index=False)

print("__________New DataFrame_____________")
df1 = pd.DataFrame({
    "caste" : ["jutt","arain","rajpoot","ghumman"],
    "marks" : [100,50,75,55]
})
print(df1)

print("__________One More DataFrame_____________")
df2 = pd.DataFrame({
    "caste" : ["mrasi","arain","dulla","brand"],
    "marks" : [100,50,75,55]
})
print(df2)


#df1 and df2 ko merge krna hai ab
print("__________Merged DataFrame_____________")
print(pd.concat([df1,df2]))

df1 = pd.DataFrame({"name" : ["Basharat","Arslan"],"Roll_No":[1,2]}) #age is mein Awais ka name or roll_no ho
print(df1)
df2 = pd.DataFrame({"name" : ["Basharat","Arslan"],"Chest_No":[11,12]}) #lekin is mein name nhii hai to osko show nhii kia jaye ga
print(df2)

#df1 and df2 ko name pr merge krna hai ab
#age 1 DataFrame mein 1 name ka bnda hai lekin dosry DataFrame mein vo nhii hai to osko show nhii kia jaye ga.
print(pd.merge(df1,df2,on="name"))

print("__________Condition Lgaa K Data Filter Krna_____________")
high_roll_no = df[df["Roll_No"] > 3]
print(high_roll_no)
print("__________index 0 Row Ka Data Dy_____________")
print(df.loc[0])
print("___________Index 0 sy 2 Row Ka Data____________")
print(df.iloc[0:2])
print("__________New Column Condition Lgaa K_____________")
def ba(a):
    if a > 10:
        return "Pass"
    else:
        return "Fail"
df["Grade"] = df["zero+1"].apply(ba)
print(df)
print(df.to_excel("Book1.xlsx",index=False))

print("__Grades Ka Group Bnaa K Hr Group Ki Salary Ka Mean Nikalna__")
avg_salary = df.groupby("Grade")["Salary"]
print(avg_salary)

print("___________Sorting____________")
df_sorted = df.sort_values(by="Salary",ascending=False)
print(df_sorted)
print("__________Sb Columns Ka Name List Mein_____________")
print(df.columns)
print("__________Rows and Columns Count_____________")
print(df.shape)
print("___________Grade Column Ki Unique Vlaue Btaye Ga____________")
print(df["Grade"].unique())
print("___________Kitni Unique Values Hain Btaye Ga____________")
print(df["Grade"].nunique())
print("___________If Same Row 2 Times Then Delete____________")
df.drop_duplicates()
print(df)
print("__________pass 3,fail 3 aysy count kry ga_____________")
print(df["Grade"].value_counts())
print("__________Hr Column Mein Kitny Nan Han_____________")
print(df.isna().sum())
print("__________vo rows jahan salary missing nahi hai_____________")
print(df[df["Salary"].notna()])
print("_______________________")