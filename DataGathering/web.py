import pandas as pd
import numpy as np
import requests
from bs4 import BeautifulSoup

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 6.3; win64; x64) AppleWebKit/537.36(KHTML , like Gecko) Chrome/80.0.3987.162 Safari/537.36'}
webpage = requests.get("https://www.ambitionbox.com/list-of-companies?page=1",headers = headers).text

soup = BeautifulSoup(webpage, 'lxml')


company = soup.find_all('div', class_= 'flex cursor-pointer px-5 pt-5 gap-2 max-md:px-3 max-md:pt-4')
print(len(company))
name =[]
rating = []
reviews = []

company_qualities=soup.find_all('div' , class_ = 'flex justify-evenly pl-[55px] pr-5 max-md:justify-start max-md:gap-[25px] max-md:overflow-x-scroll max-md:px-3 max-md:pl-[60px] max-md:[scrollbar-width:none] max-md:[&amp;::-webkit-scrollbar]:hidden')
print(len(company_qualities))