 s# # 1️⃣ Import WebDriver
# from selenium import webdriver
# #hink of WebDriver as a remote control for the browser 🎮.
#
# #2️⃣ Import Chrome Options
# from selenium.webdriver.chrome.options import Options
# #👉 This imports the Options class, which is used to customize Chrome’s behavior
# (for example: maximize window, run in headless mode, disable notifications).
#
# #3️⃣ Create an Options Object
# options = Options()
# #👉 Here, we create an empty Chrome options object.
# #This object will store all the settings we want to apply to Chrome before it opens.
#
# #4️⃣ Add Argument: Start Maximized
# #options.add_argument("--start-maximized")
# #👉 This tells Chrome to open in full screen.
# #Without this, Chrome may open in a small window.

# #5️⃣ Launch Chrome Browser
# driver = webdriver.Chrome(options=options)
# #👉 This line:Starts Google Chrome
# # Uses Selenium Manager to automatically find the correct ChromeDriver
# #Applies the options you set (maximized window)
#
# # 📌 No need to:
# # Download ChromeDriver
# # Set driver path
# # Create a Service object
# # Selenium handles everything automatically.
#
# #6️⃣ Open a Website
# driver.get("https://www.google.com")
#
#
# # 👉 This tells the browser:
# # “Go to this URL”
# # Chrome will open Google.com.
# # 🔁 How the Flow Works (In Simple Words)
# # Selenium starts Chrome
# # Chrome opens in maximized mode
# # Selenium controls Chrome
# # Chrome navigates to Google
#
# # 🧠 Important Notes
# #
# # driver = browser controller
# # options = browser settings
# # Selenium 4.40.0 automatically manages ChromeDriver
# # Works with Chrome version 144
#
# driver.quit()m,
#option1
#from selenium.webdriver.chrome.options import Options
# ops = Options()

#option2
# ops = webdriver.ChromeOptions()
#both option 1 and 2 are correct

ops.add_argument("--disable-notifications")#use in headlessmode


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

ops = webdriver.ChromeOptions()
ops.add_argument("--start-maximized")
ops.add_experimental_option("detach",True)
ops.add_argument("disable-notification")

driver = webdriver.Chrome(options=ops)

#APPLICATION COMMANDS-----------------

# driver.get("https://opensource-demo.orangehrmlive.com/")
# WebDriverWait(driver,50)
# driver.maximize_window()
# print(driver.title)
# print(driver.current_url)
# print(driver.page_source)

#CONDITIONAL COMMANDS-------------
# driver.get("https://demo.nopcommerce.com/")
# driver.maximize_window()
# searchbox=driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
# print(searchbox.is_displayed())
# print(searchbox.is_enabled())
# rd_e=driver.find_element(By.XPATH,"//input[@id='pollanswers-1']")
# rd_e.click()
# print(rd_e.is_selected())
# rd_g=driver.find_element(By.XPATH,"//input[@id='pollanswers-2']")
# print(rd_g.is_selected())

#BROWSER COMMANDS---------------------
# close() close one browser window (parent browser)
# quit() All browser close, Internally killing browser process

#NAVIGATIONAL COMMANDS---------------------------
# driver.get("https://www.flipkart.com/")
# driver.get("https://www.amazon.com/")
# driver.back()
# driver.forward()
# driver.refresh()
# driver.quit()

#FIND ELEMENT VS FIND ELEMENTS-----------

#1LOCATOR MATCHING WITH SINGLW WEB ELEMENT

# driver.get("https://money.rediff.com/gainers")
# driver.find_element(By.LINK_TEXT,"Sign In").click()

#FIND ELEMENT METHOD
# driver.get("https://www.flipkart.com/")
# driver.maximize_window()
#
# #LOCATOR MATCHING WITH SINGLE WEB ELEMENT
# element=driver.find_element(By.CSS_SELECTOR,"a[title='Login']")
# print(element.text)
#
# #2LOCATOR MATCHING WITH MULTIPLE WEB ELEMENT
# element=driver.find_element(By.CSS_SELECTOR,".HlWMPX")
# print(element.text)#print first element text
#
# #3ELEMENT NOT AVAILABLE THROW NO ELEMENT EXCEPTION
# # element=driver.find_element(By.CSS_SELECTOR,".HlWMP")
# # print(element.text)
#
# ###FIND ELEMENTS
# #LOCATOR MATCHING WITH MULTIPLE WEB ELEMENT
#
# element1=driver.find_elements(By.CSS_SELECTOR,"a[title='Login']")
# print(element1[0].text) #element1.text not because it return web element in form of list
#
# #LOCATOR MATCHING WITH MULTIPLE WEB ELEMENT
#
# elements1=driver.find_elements(By.CSS_SELECTOR,".HlWMPX")
# print(len(elements1))
# print(element1[0].text)
# for ele in elements1:
#     print(ele.text)
#
# #ELEMENT NOT AVAILABLE-------Not throw exception
# element2=driver.find_elements(By.CSS_SELECTOR,".HlWMP")
# print(len(element2))

# text vs get_attribute('value')
#text- always return inner text of elemengt
#get_attribute-always return any attribute of web element ex-id,class,title,value--
searchbox=driver.find_element(By.CSS_SELECTOR,"input[title='Search for Products, Brands and More']")
searchbox.clear()
searchbox.send_keys("kurti")
# print("text value: ",searchbox.text)
# print("Attribute value: ",searchbox.get_attribute('value'))
#
# button=driver.find_element(By.CSS_SELECTOR,"a[title='Login']")
# print(button.text)
# print(button.get_attribute('value'))
# print(button.get_attribute('class'))

#-------------------------------------------------------------------------------------------------------------

# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/")
# driver.maximize_window()
#
# #The major difference between implicit and explicit wait is that: Implicit wait is applicable to all the elements in the test script,
# # Explicit wait applies to the specific element only.
#
# WebDriverWait(driver,10).until(EC.element_to_be_clickable((By.NAME,"username"))).send_keys("Admin")
# driver.find_element(By.NAME,"password").send_keys("admin123")
# driver.find_element(By.XPATH,"//*[@id='app']/div[1]/div/div[1]/div/div[2]/div[2]/form/div[3]/button").click()

#------------------------------------------------------------------------------------------------------------------
#from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
# driver.get("https://text-compare.com/")
#
# driver.implicitly_wait(10)
#
# input1=driver.find_element(By.XPATH,"//*[@id='inputText1']")
# input2=driver.find_element(By.XPATH,"//*[@id='inputText1']")
#
# input1.send_keys("welcome to selenium")
#
# act=ActionChains(driver)
# Creates an ActionChains object.
# driver is the Selenium WebDriver instance.
# All keyboard and mouse actions will be stored in act.
#
# #input1-ctrl+a
# act.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
#
# #input1-ctrl+c
# act.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
#
# #press TAB key to navigate to second input box
# act.send_keys(Keys.TAB)
#
# #input2-ctrl+v
# act.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()

#-------------------------------------------------------------------------------------------------------
#Day7A
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
#
# #SELECT ON CHECKBOX
# checkbox=driver.find_element(By.CSS_SELECTOR,"#sunday")
#
# #SELECT ALL CHECKBOXES
# checkboxes=driver.find_elements(By.XPATH,"//input[@class='form-check-input' and contains(@id,'day')]")
# for checkbox in checkboxes:
#     checkbox.click

# for i in range (len(checkboxes)):
#     checkbox[i].click()

#SELECT MULTIPLE CHECKBOXES
# for checkbox in checkboxes:
#     weekname=checkbox.get_attribute('id')
#     if weekname=='monday' or weekname=='wednesday':
#         checkbox.click()

#SELECT LAST 2 CHECKBOXES( TOTAL CHECKBOXES=7   7-2=5)
# for i in range(len(checkboxes)-2,len(checkboxes)):
#     checkboxes[i].click()

#
# #SELECT FIRST TWO CHECKBOX
# for i in range(len(checkboxes)):
#     if i<2:
#         checkboxes[i].click()
# #CLEARING all checkboxes
# for checkbox in checkboxes:
#     if checkbox.is_selected():
#         checkbox.click()

#-----------------------------------------------------------------------------------------------------------------------
# driver.get("https://www.flipkart.com/")
# driver.maximize_window()

#CLICK ON LINK
# driver.find_element(By.LINK_TEXT,"Login").click()
# driver.find_element(By.PARTIAL_LINK_TEXT,"Log").click()

#FIND NO. OF LINK IN A PAGE
# links=driver.find_elements(By.TAG_NAME,"a")
# print(len(links))
#
# for link in links:
#     print(link.text)
#---------------------------------------------------------------------------------------
# import requests as request
#
# driver.get("http://www.deadlinkcity.com/")
# driver.maximize_window()
#
# #request module hit url to server and server give response,url is not open by browser.
# # In this some network related exception also thrown when work with client and server
#
# links=driver.find_elements(By.TAG_NAME,"a")
# count=0
# for link in links:
#     url=link.get_attribute("href")
#     try:
#         response=request.head(url)
#     except:
#         None
#
#     if response.status_code>400:
#         print(url,"url is broken link")
#         count+=1
#     else:
#         print(url,"is valid link")
# print("Total no. of broken link",count)

#-------------------------------------------------------------------------------

# driver.get("https://www.hyrtutorials.com/p/html-dropdown-elements-practice.html")
# driver.maximize_window()
#
# #SELECT OPTION FROM DROPDOWN
# dropoption=Select(driver.find_element(By.ID,"course"))
# # dropoption.select_by_visible_text("Java")
# # dropoption.select_by_value("java")
# # dropoption.select_by_index(2)
#
# # ALLOPTIONS IF SELECT TAG IS PRESENT
# alloptions=dropoption.options
# print(len(alloptions))

# for option in alloptions:
#     if option.text=="Java":
#         option.click()
#         break
#------------------------------------------------------------------------------------------------------

from selenium.webdriver.support.select import Select
driver.get("https://www.hyrtutorials.com/p/html-dropdown-elements-practice.html")
driver.maximize_window()

#SELECT OPTION FROM DROPDOWN
# dropoption=Select(driver.find_element(By.ID,"course"))
# # dropoption.select_by_visible_text("Java")
# # dropoption.select_by_value("java")
# # dropoption.select_by_index(2)
#
# # ALLOPTIONS IF SELECT TAG IS PRESENT
# alloptions=dropoption.options
# print(len(alloptions))
#
# # for option in alloptions:
# #     if option.text=="Java":
# #         option.click()
# #         break

#__________________________________________________________________________________________
# import time
# driver.get("https://the-internet.herokuapp.com/javascript_alerts")
#
# driver.find_element(By.XPATH,'//*[@id="content"]/div/ul/li[3]/button').click()
# time.sleep(5)
#
# alertwindow=driver.switch_to.alert
# print(alertwindow.text)
#
# alertwindow.send_keys('welcome')#you will not see this value is entering in the searchbox.
# alertwindow.accept()#closing alertwindow by using ok button
# #alertwindow.dismiss()#closing alertnwindow by using cancel button

#-----------------------------------------------------------------------------------------------

# driver.get("https://the-internet.herokuapp.com/basic_auth")


#when you click on link authentication popup will appear
# so we will provide user name and password in link itself
# http://username:password@url

# driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
# driver.maximize_window()

#----------------------------------------------------------------------------------------------
#8DFrame
# driver.switch_to.frame(driver.find_element(By.CSS_SELECTOR,"frame[src='frame_2.html']"))#switch to frame2
# driver.find_element(By.NAME,"mytext2").send_keys("welcome Again")
# driver.switch_to.default_content()
#--.
# outerframe=driver.find_element(By.XPATH,"/html/frameset/frameset/frame[2]")
# driver.switch_to.frame(outerframe)
# driver.find_element(By.XPATH,"//input[@name='mytext3']").send_keys("Hello")
#
# innerframe=driver.find_element(By.XPATH,"/html/body/center/iframe")
# driver.switch_to.frame(innerframe)
# driver.find_element(By.CSS_SELECTOR,".AB7Lab").click()#class value was AB7Lab Id5V1 but we ignore after space value
#
# driver.switch_to.parent_frame()#switch to parent frame
#-------------------------------------------------------------------------------------------------------
#Day8E
# from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.common.action_chains import ActionChains
#
# driver.get("https://testautomationpractice.blogspot.com/")
#
# time.sleep(2)
#
# # Step 3: Get parent window ID
# parent_window = driver.current_window_handle
# print("Parent Window ID:", parent_window)
#
# # Step 4: Locate a link
# link = driver.find_element(By.XPATH,'//*[@id="PageList2"]/div/ul/li[3]/a')
#
#
# # Step 5: Perform Control + Click to open in new window
# actions = ActionChains(driver)
# actions.key_down(Keys.CONTROL).click(link).key_up(Keys.CONTROL).perform()
#
# time.sleep(2)
# windowIDs=driver.window_handles
#
# for id in windowIDs:
#     print(id)
#
#
# parentwindowid=windowIDs[0]
# childwindowid=windowIDs[1]
#
# driver.switch_to.window(parentwindowid)
# print(driver.title)
#
# driver.switch_to.window(childwindowid)
# print(driver.title)

# # to return back to main parent window use
#  driver.defaultwindow
#
#
# driver.quit()

#--------------------------------
#Perform Contrl A
#act.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()

#Control + click on webelement to open link in new window
#act.key_down(Keys.CONTROL).click(element).key_up(Keys.CONTROL).perform()

#-------------------------------------
#if you want to open different url on next tab
# # Step 4: Open new tab (WITHOUT JavaScript)
# driver.switch_to.new_window('tab')
#
# # Step 5: Open another website in new tab
# driver.get("https://www.facebook.com")

#___________________________________________________________________________________________________
#9B
# 1)count no of rows and coloumn
# 2)Read specific row and coloumn data
# 3)Read all rows and coloumn data
# 4)Read data base on condition(list books and name whose author is mukesh)
#cocunt no of mukesh
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
#
# rowcount=len(driver.find_elements(By.XPATH,'//*[@id="HTML1"]/div[1]/table/tbody/tr'))#we can write // if do not want to write tbody//*[@id="HTML1"]/div[1]/table//tr
# print(rowcount)
# coloumncount=len(driver.find_elements(By.XPATH,'//*[@id="HTML1"]/div[1]/table//tr[1]/th'))
# print(coloumncount)

#Read 5th row 2nd coloumn data.
# data1=driver.find_element(By.XPATH,'//*[@id="HTML1"]/div[1]/table/tbody/tr[5]/td[2]')
# print(data1.text)

# for r in range(2,rowcount+1):
#     for c in range(1,coloumncount+1):
#         data2=driver.find_element(By.XPATH,"//*[@id='HTML1']/div[1]/table//tr["+str(r)+"]/td["+str(c)+"]").text
#         print(data2,end='  ')#prnt all coloumn data in single row with space specified after
#     print()#create empty row
#
#
# for r in range(2,rowcount+1):
#     author = driver.find_element(By.XPATH, "//*[@id='HTML1']/div[1]/table//tr[" + str(r) + "]/td[2]")
#     if author.text=="Mukesh":
#         book=driver.find_element(By.XPATH,"//*[@id='HTML1']/div[1]/table//tr[" + str(r) + "]/td[1]").text
#         print(book)

# count=0
# for r in range(2,rowcount+1):
#     author = driver.find_element(By.XPATH, "//*[@id='HTML1']/div[1]/table//tr[" + str(r) + "]/td[2]")
#     if author.text=="Mukesh":
#         count+=1
# print(count)

#------------------------------------------------------------------------------------------------------------------------
#101A
# driver.get("https://jqueryui.com/datepicker/")
# driver.switch_to.frame(0)
#
# # driver.find_element(By.XPATH,"//input[@id='datepicker']").send_keys("07/07/2024")
# month="December"
# year="2024"
# date="15"
#
# driver.find_element(By.XPATH,"//input[@id='datepicker']").click()
#
#
# while True:#if we do not know starting and end date of loop then
#     MONTH = driver.find_element(By.XPATH,"//span[@class='ui-datepicker-month']").text
#     YEAR=driver.find_element(By.XPATH,"//span[@class='ui-datepicker-year']").text
#     if MONTH==month and YEAR==year:
#         break
#     else:
#         driver.find_element(By.XPATH,"//*[@id='ui-datepicker-div']/div/a[2]/span").click()
#
# dates=driver.find_elements(By.XPATH,"//*[@id='ui-datepicker-div']/table/tbody/tr/td/a")
# for Date in dates:
#     if Date.text==date:
#         Date.click()
#-----------------------------------------------------------------------------------------------
# from selenium.webdriver.support.select import Select
#
# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
#
# driver.find_element(By.XPATH,'//*[@id="dob"]').click()
# dropoption_y=Select(driver.find_element(By.XPATH,'//*[@id="ui-datepicker-div"]/div[1]/div/select[2]'))
# dropoption_y.select_by_visible_text("1992")
# dropoption_m=Select(driver.find_element(By.XPATH,'//*[@id="ui-datepicker-div"]/div[1]/div/select[1]'))
# dropoption_m.select_by_visible_text("Oct")
# dates=driver.find_elements(By.XPATH,"//*[@id='ui-datepicker-div']/table/tbody/tr/td/a")
#
# for date in dates:
#     if date.text=="11":
#         date.click()

#---------------------------------------------------------------------------
#11A Mouse Hover
# driver.get("https://demo.nopcommerce.com/")
# driver.maximize_window()
#
# apparel=driver.find_element(By.LINK_TEXT,"Apparel ")
# clothing=driver.find_element(By.LINK_TEXT,"Clothing ")
# act=ActionChains(driver)
# act.move_to_element(apparel).move_to_element(clothing).click().perform()
#_________________________________________________________________________
#from selenium.webdriver import ActionChains
#11B Right Click
# driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
# driver.maximize_window()
#
# button=driver.find_element(By.XPATH,"/html/body/div[1]/section/div/div/div/p/span")#we cannot inspect this we have to click anywhere inspect then click on arrow and then on this button
# act=ActionChains(driver)
# act.context_click(button).perform()

#____________________________________________________________________________
#11C Double click
# driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml5_ev_ondblclick3")
# driver.maximize_window()
#
# driver.switch_to.frame("iframeResult")
# field1=driver.find_element(By.XPATH,"//input[@id='field1']")
# field1.clear()
# field1.send_keys("welcome")
# button=driver.find_element(By.XPATH,"/html/body/button")
#
# act=ActionChains(driver)
# act.double_click(button).perform()

#________________from selenium.webdriver import ActionChains

driver.get("https://testautomationpractice.blogspot.com/")

source=driver.find_element(By.ID,"draggable")
target=driver.find_element(By.ID,"droppable")

act=ActionChains(driver)
act.drag_and_drop(source,target).perform()

 #________________________________________________________________________
#11E Slide
# from selenium.webdriver import ActionChains
#
# driver.get("https://www.jqueryscript.net/demo/Price-Range-Slider-jQuery-UI/")
#

 //driver.maximize_window()
#
# min_slider=driver.find_element(By.XPATH,"//*[@id='slider-range']/span[1]")
# max_slider=driver.find_element(By.XPATH,"//*[@id='slider-range']/span[2]")
#
# print("slider location before moving-------------")
# print(min_slider.location)
# print(max_slider.location)
#
# act=ActionChains(driver)
# act.drag_and_drop_by_offset(min_slider,100,0).perform()#min_slider move by 100 on x axis and 0 on y.
# act.drag_and_drop_by_offset(max_slider,-100,0).perform()
# print("slider location after moving-------------")
# print(min_slider.location)
# print(max_slider.location)

#________________________________________________________________________________________________
#11F

#driver.implicitly_wait(50)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
#
# #SCROLL BY PIXEL
# # driver.execute_script("window.scrollBy(0,50)")#This is standard syntax
# # value=driver.execute_script("return window.pageYOffset")#YO both are capital
# # print("number of pixels moved: ",value)
#
# #scroll until element is visible(india flag)
# country=driver.find_element(By.ID,"country")
# driver.execute_script("arguments[0].scrollIntoView();",country)#this is arguments not argument
# value=driver.execute_script("return window.pageYOffset;")
# print(value)
#
# print("no of pixel moved: ",value)
#
# #scroll page until end
#
# # driver.execute_script("window.scrollBy(0,document.body.scrollHeight)")
# # value=driver.execute_script("return window.pageYOffset;")
# # print(value)
#___________________________________________________________________________________
# driver.implicitly_wait(10)
#
# driver.get("https://jqueryui.com/resizable/")
# driver.maximize_window()
#
# Frame=driver.find_element(By.CLASS_NAME,'demo-frame')
# driver.switch_to.frame(Frame)
# act=ActionChains(driver)
#
# resize=driver.find_element(By.XPATH,'//*[@id="resizable"]/div[3]')
# print(resize.location)
#
# act.drag_and_drop_by_offset(resize,50,60).perform()
# print(resize.location)

#________________________________________________________________________________________

# import os
# location=os.getcwd()
# preferences={"download.default_directory":location} #This sets the default download folder.
#
# # Files downloaded by Chrome will be saved in your project folder.
# ops = webdriver.ChromeOptions()
# ops.add_experimental_option("detach", True)
# ops.add_argument("--start-maximized")
# ops.add_experimental_option("prefs",preferences)#Applies the download folder setting to Chrome
# driver=webdriver.Chrome(options=ops)
#
# driver.get("https://www.python.org/downloads/")
# driver.fiy3fsfgqagzxvvxnd_element(By.ID,"touchnav-wrapper").click()
#_______________________________________________________________________________________________________________________

#12database
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/")
# driver.implicitly_wait(10)
# driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[1]/div/div[2]/input').send_keys("Admin")
# driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[2]/div/div[2]/input').send_keys("admin123")
# driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div/div[1]/div/div[2]/div[2]/form/div[3]/button').click()
#
# driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div[1]/aside/nav/div[2]/ul/li[2]/a/span').click()
# driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div[1]/header/div[2]/nav/ul/li[3]').click()
#
# driver.find_element(By.NAME,'firstName').send_keys("Admin")
# driver.find_element(By.NAME,'lastName').send_keys("Admin123")
# driver.find_element(By.XPATH,'//*[@id="app"]/div[1]/div[2]/div[2]/div/div/form/div[1]/div[2]/div[1]/div[2]/div/div/div[2]/input').send_keys("1234")
# # driver.find_element(By.XPATH, "//input[@type='file']").send_keys(r"D:\123.jpg")
# driver.find_element(By.XPATH, '//*[@id="app"]/div[1]/div[2]/div[2]/div/div/form/div[1]/div[1]/div/div[2]/input').send_keys(r"D:\123.jpg")
# #******Please take XPATH for input tag, not for button tag, for other tag file will not upload

#_________________________________________________________________________________________________________________________

#13A Bootsrap_Download
# driver.get("https://demoqa.com/select-menu")
# select_one=driver.find_element(By.ID,"selectOne")
# select_one.click()
# mr_option=driver.find_element(By.XPATH, "//div[text()='Mr.']")#I am not able to find element by inspect so i created xpath myself
# mr_option.click()

#------------------------
# driver.find_element(By.XPATH,'//*[@id="withOptGroup"]/div/div[1]/div[2]').click()
# driver.find_element(By.XPATH, "//*[text()='Group 1, option 1']").click()
#________________________________________________________________________
# driver.get("https://demoqa.com/select-menu")
# driver.find_element(By.XPATH,'//*[@id="withOptGroup"]/div/div[1]/div[2]').click()
# driver.find_element(By.XPATH, "//div[text()='Another root option']").click()# or //div[text()='Another root option' and contains(@class,'option')]

# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
#
# driver.find_element(By.XPATH,"//*[@id='billing_country_field']/span/span/span[1]/span/span[2]").click()
# countries=driver.find_elements(By.XPATH,"/html/body/span/span/span[2]/ul/li")
#6te
# #if other then select tag is present
# for country in countries:
#     if country.text=="Haiti":
#         country.click()
#         break
#------------------------------------------------------------------------

#13B Screenshot
# driver.implicitly_wait(10)
# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
# driver.save_screenshot(os.getcwd()+"\\img1.png")??for jpg and other format you will require image conversion so please use png format
#driver.save_screenshot(r"D:\Python_Project\Selenium_Project\shelu.png")
# driver.get_screenshot_as_file(os.getcwd()+"\\img2.png")
# driver.close()

#13C Tab_and_Window

#These feature are not working these are for selenium 4 please do not wasteyour time
# #DRIVER FOCUS ON PARENT WINDOW
# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
# tag=Keys.CONTROL+Keys.RETURN
# driver.find_element(By.XPATH,'//*[@id="menu-item-13"]/a').send_keys(tag)

#---------------------------------------------------------------------
#DRIVER FOCUS ON NEW WINDOW
#Open new tab and switch to new tab driver focus on new window
# driver.get("https://stackoverflow.com/")
# driver.switch_to.new_window("tab")#Near by new window is open
# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")

#-------------------------------------------------------------------
# #New browser window will open
# driver.get("https://stackoverflow.com/")
# driver.switch_to.new_window("window")In same window new blank window open
# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
#_________________________________________________________________________

#13DCookies
# driver.get("https://stackoverflow.com/")
# cookies=driver.get_cookies()
# print(len(cookies))
#
#
# for c in cookies:
#     print(c)
#     print(c.get('domain'),":",c.get("expiry"))
# driver.add_cookie({'name':'prov1','value':'123'})
# print(len(cookies))
# driver.delete_cookie("prov")
# driver.delete_all_cookies()
# cookies=driver.get_cookies()
# print(len(cookies))#1 because driver is not allowing to delete 1 cookies
#----------------------------------------------------------------------------
#13E Headless Mode
# ops.add_argument("--headless=new")
# driver.get("https://stackoverflow.com/")
# print(driver.title)
# print(driver.current_url)
#--------------------------------------------------------------------------
# Java script click
# calculate = driver.find_element(By.XPATH, "//div[@class='cal_div']//a[1]")
# driver.execute_script("arguments[0].click();", calculate)

#________________________________________________________
#XLUtils
# import openpyxl
# from openpyxl.styles import PatternFill
#
# def getRowCount(file,sheetName):
#     workbook=openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     return(sheet.max_row)
#
# def getColoumnCount(file,sheetName):
#     workbook=openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     return (sheet.max_column)
#
# def readData(file,sheetName,rowno,coloumnno):
#     workbook=openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     return sheet.cell(rowno,coloumnno).value
#
# def writeData(file,sheetname,rowno,coloumnno,data):
#     workbook=openpyxl.load_workbook(file)
#     sheet=workbook[sheetname]
#     sheet.cell(rowno,coloumnno).value=data
#     workbook.save(file)
#
# def fillGreenColor(file,sheetName,rowno,coloumnno):
#     workbook=openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     greenFill = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
#     sheet.cell(rowno,coloumnno).fill=greenFill
#     workbook.save(file)
#
# def fillRedColor(file,sheetName,rowno,coloumnno):
#     workbook=openpyxl.load_workbook(file)
#     sheet=workbook[sheetName]
#     redFill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")
#     sheet.cell(rowno, coloumnno).fill = redFill
#     workbook.save(file)
#________________________________________________________
#Clcualte Interest

# import openpyxl
# import XLUtils
# import time
# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.service import Service

# serv_obj=Service(r"C:\Driver\chromedriver-win64\chromedriver-win64\chromedriver.exe")
# ops=webdriver.ChromeOptions()
# ops.add_experimental_option("detach",True)
# driver=webdriver.Chrome(service=serv_obj,options=ops)
#
# from selenium.webdriver.support.select import Select
# driver.implicitly_wait(10)

# driver.get("https://www.moneycontrol.com/fixed-income/calculator/state-bank-of-india-sbi/fixed-deposit-calculator-SBI-BSB001.html")
# driver.maximize_window()

file="D:\\Python_Project\\Selenium_Project\\Day14\\CalculateData.xlsx"

workbook=openpyxl.load_workbook(file)
sheet=workbook['Sheet1']
rowcount=XLUtils.getRowCount(file,"Sheet1")
print(rowcount)

# ##Reading data from excel
# for r in range(2,rowcount+1):
#     Principal=XLUtils.readData(file,"Sheet1",r,1)
#     RateOfInterest=XLUtils.readData(file,"Sheet1",r,2)
#     Period=XLUtils.readData(file,"Sheet1",r,3)
#     Day=XLUtils.readData(file,"Sheet1",r,4)
#     Frequency=XLUtils.readData(file,"Sheet1",r,5)
#     Exp_Maturity=XLUtils.readData(file,"Sheet1",r,6)
#
# ##Passing data to application
#     driver.find_element(By.XPATH,"//*[@id='principal']").send_keys(Principal)
#     driver.find_element(By.XPATH,'//*[@id="interest"]').send_keys(RateOfInterest)
#     driver.find_element(By.XPATH,'//*[@id="tenure"]').send_keys(Period)
#
#     perioddrp=Select(driver.find_element(By.XPATH,'//*[@id="tenurePeriod"]'))
#     perioddrp.select_by_visible_text(Day)
#
#     freqdrp=Select(driver.find_element(By.XPATH,'//*[@id="frequency"]'))
#     freqdrp.select_by_visible_text(Frequency)
#
#     element=driver.find_element(By.XPATH,"//div[@class='cal_div']//a[1]")# ERROR-is not clickable at point (607, 426)IT WOULD OVERLAP BY OTHER,The execute_script()
#     method has 2 parameters. The first is the script,
#     # second is a vararg in which you can place any parameters used in the script. In this case we only need the element as parameter,
#     # but since it is a vararg our element is the first in the collection. For example you could also do driver.execute_script("arguments[0].click();
#     # arguments[1].click();" element1, element2) This would click both elements passed
#
#     driver.execute_script("arguments[0].click();", element)
#
#     act_maturity=driver.find_element(By.XPATH,'//*[@id="resp_matval"]/strong').text
#
#     #ValidAtion
#     if float(Exp_Maturity) == float(act_maturity):
#         print("test passed")
#         # XLUtils.writedata(file,"Sheet1",r,8,"Passed")
#         # XLUtils.fillGreenColor(file,"Sheet1",r,8)
#     else:
#         print("test failed")
#         # XLUtils.writeData(file,"Sheet1",r,8,"Failed")
#         # XLUtils.fillRedColor(file,"Sheeet1",r,8)


#     clear=driver.find_element(By.XPATH, '//*[@id="fdMatVal"]/div[2]/a[2]/img')
#     driver.execute_script("arguments[0].click();", clear)
+#     time.sleep(2)
# driver.close()
#______________________________________________________________________________________________________
#Find out colour of webelement
# from selenium.webdriver.support.color import Color
#
# driver = webdriver.Chrome()
# driver.get("https://testautomationpractice.blogspot.com/")
#
# element=driver.find_element(By.NAME,"start")
# colour=element.value_of_css_property("color")#"color" (text),"background-color","border-color"
# print(colour)
# bc_colour=element.value_of_css_property("background-color")
# print(bc_colour)
#
# hex_value=Color.from_string(colour).hex
# print(hex_value)
#__________________________________________________________________________________________________
#Apart from sendkeys, are there any different ways, to type content onto the editable field?

# Method1  Locate element
# box = driver.find_element(By.ID, "name")
# # Use JavaScriptExecutor
# driver.execute_script("arguments[0].value='Deepshikha';", box)

#Method 2 Without locating element separately

#driver.execute_script("document.getElementById('name').value='Deepshikha';")
#--------------------------------------------------------------------------------------------------
# Ans.	Some of the commonly seen exception in selenium are-
#
# 1.NoSuchElementException - When no element could be located from the locator provided.
# 2.ElementNotVisibleException - When element is present in the dom but is not visible.
# 3.NoAlertPresentException - When we try to switch to an alert but the targeted alert is not present.
# 4.NoSuchFrameException - When we try to switch to a frame but the targeted frame is not present.
# 5.NoSuchWindowException - When we try to switch to a window but the targeted window is not present.
# 6.TimeoutException - When a command execution gets timeout.
# 7.InvalidElementStateException - When the state of an element is not appropriate for the desired action.
# 8.NoSuchAttributeException - When we are trying to fetch an attribute's value but the attribute is not correct
# 9.WebDriverException - When there is some issue with driver instance preventing it from getting launched.[