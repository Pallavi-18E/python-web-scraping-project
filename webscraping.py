import requests
import pandas
from bs4 import BeautifulSoup

response=requests.get("https://www.flipkart.com/search?q=iphone+17&sid=tyy%2C4io&as=on&as-show=on&otracker=AS_QueryStore_OrganicAutoSuggest_1_2_na_na_na&otracker1=AS_QueryStore_OrganicAutoSuggest_1_2_na_na_na&as-pos=1&as-type=HISTORY&suggestionId=iphone+17%7CMobiles&requestId=8e0ed162-5595-42a9-8edf-fe0a4d5438e3")
#print(response)
soup=BeautifulSoup(response.content,'html.parser')
#print(soup)
names=soup.find_all('div',class_='RG5Slk')
name=[]
for i in names[0:10]:
    d=i.get_text()
    name.append(d)
print(name)    
prices=soup.find_all('div',class_="hZ3P6w DeU9vF")
price=[]
for i in prices[0:10]:
    d=i.get_text()
    price.append(d)
print(price)   

ratings=soup.find_all('div',class_="MKiFS6")
rate=[]
for i in ratings[0:10]:
    d=i.get_text()
    rate.append(float(d))
print(rate)  
 
features=soup.find_all('li',class_="DTBslk")
feature=[]
for i in features[0:10]:
    d=i.get_text()
    feature.append(d)
print(feature)    

links=soup.find_all('a',class_="k7wcnx")
link=[]
for i in links[0:10]:
    d="https://www.flipkart.com/"+i['href']
    link.append(d)
print(link)    


images=soup.find_all('img',class_="UCc1lI")
image=[]
for i in images[0:10]:
    d=i['src']
    image.append(d)
print(image)    

df= pandas.DataFrame()
print(df)
data={'Names':name,
      'Price':price,
      'Features':feature,
      'ratings':rate,
      'Images':image,
      'Links':link
      }
print(data)

df = pandas.DataFrame(data)
print(df)
df.to_csv("Mobiles_data.csv")












