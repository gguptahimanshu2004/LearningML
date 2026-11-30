import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 6.3; win64; x64) AppleWebKit/537.36(KHTML , like Gecko) Chrome/80.0.3987.162 Safari/537.36'}
webpage = requests.get("https://www.ambitionbox.com/list-of-companies?page=1",headers = headers).text
webpage1 = requests.get("https://www.ambitionbox.com/list-of-companies?page=1",headers = headers)

soup = BeautifulSoup(webpage, 'lxml')


company = soup.find_all('div', class_= 'flex cursor-pointer px-5 pt-5 gap-2 max-md:px-3 max-md:pt-4')

name =[]
rating = []
reviews = []

#company_qualities=soup.find_all('div' , class_ = 'flex justify-evenly pl-[55px] pr-5 max-md:justify-start max-md:gap-[25px] max-md:overflow-x-scroll max-md:px-3 max-md:pl-[60px] max-md:[scrollbar-width:none] max-md:[&amp;::-webkit-scrollbar]:hidden')
company_qualities=soup.find_all('div' , class_ = 'flex')
salaries = []
interviews = []
jobs = []
benefits = []


for i in company:
    name.append(i.find('h2').text.strip())
    rating.append(i.find('span',class_ = 'text-primary-text font-pn-700 text-sm !text-[14px] !leading-[14px]').text.strip())
    reviews.append(i.find('span', class_="pl-1 text-[14px] font-pn-400 leading-5 text-[#4E597B] max-md:text-[12px]").text.strip())

'''for i in company_qualities:
    a = i.find('a', class_='flex w-auto cursor-pointer flex-col items-start justify-between px-0 py-5 no-underline group max-md:py-4')

    if a:
        salaries.append(a.find('span').text.strip())'''
    
for i in company_qualities :
    a = i.find_all('a',class_ = 'flex w-auto cursor-pointer flex-col items-start justify-between px-0 py-5 no-underline group max-md:py-4')
print(len(a))

'''
    a = i.find_all('a',class_ = 'flex w-auto cursor-pointer flex-col items-start justify-between px-0 py-5 no-underline group max-md:py-4')
    salaries.append(a[1].find('span',class_ ='text-center text-[16px] font-pn-700 leading-6 tracking-[0.15px] text-[#2A2F4F] max-md:text-[14px] max-md:font-pn-600').text.script())
    jobs.append(a[3].find_all('a',class_="text-center text-[16px] font-pn-700 leading-6 tracking-[0.15px] text-[#2A2F4F] max-md:text-[14px] max-md:font-pn-600")[0].text.script())
    interviews.append(a[2].find_all('a',class_="text-center text-[16px] font-pn-700 leading-6 tracking-[0.15px] text-[#2A2F4F] max-md:text-[14px] max-md:font-pn-600")[0].text.script())
    benefits.append(a[4].find_all('a',class_ = "text-center text-[16px] font-pn-700 leading-6 tracking-[0.15px] text-[#2A2F4F] max-md:text-[14px] max-md:font-pn-600")[0].text.script())

d = {'name':name , 'rating':rating , 'reviews' : reviews, 'salaries':salaries}
#d = {'name':name , 'rating':rating , 'reviews' : reviews, 'salaries':salaries ,'interviews':interviews , "jobs":jobs , "benefits":benefits}
df = pd.DataFrame(d)
print(df)
'''