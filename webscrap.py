import pandas as pd
import requests 
from bs4 import BeautifulSoup

product_name = []
prices = []
description = []

for i in range(2,20):
    url = "https://www.flipkart.com/search?q=mobiles+under+50000+5g&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off&page="+str(i)

    r = requests.get(url)
    #  print(r)
    
    soup = BeautifulSoup(r.text, "lxml")

    box = soup.find("div", class_="DOjaWF gdgoEp")

    names = box.find_all("div", class_ = "KzDlHZ")

    for i in names:
         name = i.text
         product_name.append(name)

       #print(product_name)

    price = box.find_all("div", class_ = "Nx9bqj _4b5DiR")

    for i in price:
         price=i.text
         prices.append(price)

     #print(prices)

    descriptions = box.find_all("div", class_ = "_6NESgJ")

    for i in descriptions:
            descriptions=i.text
            description.append(descriptions)

        #print(description)


min_len = min(len(product_name), len(prices), len(description))
df = pd.DataFrame({"product name":product_name[:min_len], "price":prices[:min_len], "description":description[:min_len]})

df.to_csv("C:/Users/asus/Desktop/python/webscrapping_project.csv")






























#while True:
 #   np = soup.find("a" ,class_ = "_9QVEpD").get("href")
  #  cnp = "https://www.flipkart.com"+np
   # print(cnp)

 #   url = cnp
 #   r = requests.get(url)
  #  soup = BeautifulSoup(r.text, "lxml")
