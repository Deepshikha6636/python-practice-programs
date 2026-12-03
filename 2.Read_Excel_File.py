#Read excel
import pandas as pd
df=pd.read_excel("new.xlsx")#by default sheet1 data will read
# print(df)
sheet1=pd.read_excel("new.xlsx",sheet_name=0,index_col=0)
sheet2=pd.read_excel("new.xlsx",sheet_name=1,index_col=0)
# concatinating both the sheets
newData=pd.concat([sheet1,sheet2])
# print(newData)
#
# #Head() and Tail() methods in Pandas
# #To view 5 columns from the top and from the bottom
# #of the data frame, we can run the command. This head() and tail() method also take arguments as numbers for the number of columns to show.
# print(newData.head())
# print(newData.tail())
#
# #The shape() method - number of rows and columns in the data frame
# print(newData.shape)
#
# #Sort Values
# sorted_col=newData.sort_values(['English'],ascending=False)
# print(sorted_col)
# print(sorted_col.head(5))
#
# #We can get the statistical information like mean, max, min, etc. about the data frame using the describe() method as shown below:
# print(newData.describe())

#calculate seprately
print(newData['English'].mean())

#Create new coloumn in dataframe
newData['Total Marks'] = newData["English"] + newData["Maths"] + newData["Science"]
print(newData['Total Marks'].head())

#Create modified excel file using new data
newData.to_excel("Output.xlsx")







#Loading multiple sheets using Concat() method

# df=pd.read_excel(r"D:\Python_Project\PYTHON\New_Python\Day3\new.xlsx",sheet_name="Sheet2")
# #if sheet name not define by default it read sheet1
# print(df)
# df["result"]=["pass","fail"]
# df.to_excel("new.xlsx",index=False)





# print(df.isnull())
# df.to_excel("credential1.xlsx",index=False)

#Comparing expected versus actual result
# df=pd.read_excel("testdata.xlsx")
# df["Result"]=df["Expected"]==df["Actual"]
# print(df)
# df.to_excel("testdata1.xlsx")

#If i want to print data to same excel

# Read existing Excel file
# df = pd.read_excel("testdata.xlsx")

# # Add or update result column
# df["Result"] = df.apply(
#     lambda row: "PASS" if row["Expected"] == row["Actual"] else "FAIL",
#     axis=1
# )

# # Write back to SAME file
# df.to_excel("testdata.xlsx", index=False)


# import pandas as pd
#
# df = pd.DataFrame({
#     "Marks": [40, 60, 80]
# })
#
# df["Result"] = df["Marks"].apply(lambda x: "PASS" if x >= 50 else "FAIL")
# print(df)