# # Using the pandas library
# #Pandas handle two datastructures Series(1 Dimensional), dataframes(2D))
import pandas

data = pandas.read_csv("weather_data.csv")
print(data)
print(data['temp'])
#
# print(type(data))
# print(type(data["temp"]))
#
# data_dict = data.to_dict()
# print(data_dict)
#
#
temp_list = data["temp"].to_list()
print(temp_list)
print(pandas.Series(temp_list))#convert again in series data

# print(len(temp_list))

# print(data["temp"].mean())
# print(data["temp"].max())
#
#Get Data in Columns
print(data["condition"])
print(data.condition)
print(data.loc[0,"condition"])#Get single value


# # Get Data in Row
print(data[data.day == "Monday"])
print(data[data.temp == data.temp.max()])

# # Get Row data value
# monday = data[data.day == "Monday"]
# monday_temp = int(monday.temp)
# monday_temp_F = monday_temp * 9/5 + 32
# print(monday_temp_F)
#
##Create a dataframe from scratch
##Central Park Squirrel Data Analysis
# import pandas
#
# data = pandas.read_csv(r"D:\Python_Project\PYTHON\File_Handling\Day_2\2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
# grey_squirrels_count = len(data[data["Primary Fur Color"] == "Gray"])
# red_squirrels_count = len(data[data["Primary Fur Color"] == "Cinnamon"])
# black_squirrels_count = len(data[data["Primary Fur Color"] == "Black"])
# print(grey_squirrels_count)
# print(red_squirrels_count)
# print(black_squirrels_count)
#____________________________________________________________________________________________
# data_dict = {
#     "Fur Color": ["Gray", "Cinnamon", "Black"],
#     "Count": [grey_squirrels_count, red_squirrels_count, black_squirrels_count]
# }
#
# df = pandas.DataFrame(data_dict)
# df.to_csv("deeps_squirrel_count.csv")
#





# student_dict = {
#     "student": ["Angela", "James", "Lily"],
#     "score": [56, 76, 98]
# }
#
# #Looping through dictionaries:
# for (key, value) in student_dict.items():
#     #Access key and value
#     pass
#
# import pandas
# student_data_frame = pandas.DataFrame(student_dict)
#
# #Loop through rows of a data frame
# for (index, row) in student_data_frame.iterrows():
#     #Access index and row
#     #Access row.student or row.score
#     pass
#
# # Keyword Method with iterrows()
# # {new_key:new_value for (index, row) in df.iterrows()}
#
# #TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}

# import pandas
#
# data=pandas.read_csv("nato_phonetic_alphabet.csv")
# print(data)
# print(data.iterrows())
# phonetic_dict={row.letter:row.code for (index,row) in data.iterrows()}
# print(phonetic_dict)
#
#
# #
# # #TODO 2. Create a list of the phonetic code words from a word that the user inputs.
#
#word=input("Enter the word: ").upper()
#
# list1=[phonetic_dict[letter] for letter in word]
# print(list1)
#
# import pandas
# data_dict={"student":["any","james","angela"],"score":[75,56,65]}
#
# # #-----LOOPING THROUGH DICTIONARIES
# print(data_dict.items())
# for (key,value) in data_dict.items():
#     print(key)
#     print(value)
#
# #------LOOPING THROUGH DATAFRAME
# dataframe=pandas.DataFrame(data_dict)
# print(dataframe)
# for (index,row) in dataframe.iterrows():
#     print(row)
#     print(row.student)
#     if row.student=="angela":
#         print(row.score)

# #Writing Test Result to Excel
# df=pd.read_csv(r"D:\Python_Project\PYTHON\New_Python\Day3\weather_data.csv")
# print(df["temp"])#print with index
# print(df.iterrows())
# for index, row in df.iterrows():
#     print(row["temp"],row["condition"])

#Data-Driven Login Automation Example
#This data is passed to Selenium test
# df=pd.read_csv(r"D:\Python_Project\PYTHON\New_Python\Day3\credential.csv")
# # for index, row in df.iterrows():
# #     id=row["username"]
# #     pw=row["password"]
# #     print("Testing login with:", id, pw)

# #Handling missing data
# #find missing value
# print(df.isnull())
#
#
# #fill miss vlaue
# df.fillna("NA", inplace=True)