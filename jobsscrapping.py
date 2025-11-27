from bs4 import BeautifulSoup
import requests
url ="https://www.timesjobs.com/job-search?keywords=%22Python&location=&experience=&refreshed=true"
html_file=requests.get(url).text
# print(html_file)

soup = BeautifulSoup(html_file, 'html.parser')
jobs =soup.find_all('div', class_="srp-listing clearfix")

for job in jobs:
    title= job.find('h3').text
    experience= job.find('div', class_="srp-exp").text
    print(f"**************\ntitle: {title} \n experiece: {experience}\n****************")
    