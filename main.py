import json
import re
url = "https://books.toscrape.com/"
with open('booktoscarp.html','r')as f:
    data = f.read()
# email_pattern = re.findall(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",data)
page = re.findall(r'href="([^"]+\.html)"',data)
img = re.findall(r'src="([^"]+\.jpg)"',data)
img_url = [url + img for img in img]
name = re.findall(r'title="([^"]+)"',data)
price = re.findall(r"£\d.+[0-9]",data)
print("-------------name-------------")
print(name ,"\n")
print("-------------page-------------","\n")
print(page,"\n")
print("-------------img url-------------","\n")
print(img_url,"\n")
print("-------------price-------------","\n")
print(price,"\n")
