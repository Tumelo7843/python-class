import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://example.com"  # Replace with the actual URL
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Find all elements with the class 'product-grid-item ng-star-inserted'
items = soup.find_all(class_='contentPage2Template')

# Empty lists to store the data
names = []
prices = []

# Loop through each item to extract the name and price
for item in items:
    name = item.find('h2').text.strip()
    price = item.find('span', class_='price').text.strip()
    
    # Store the name and price in the lists
    names.append(name)
    prices.append(price)

# Create a DataFrame
df = pd.DataFrame({'Name': names, 'Price': prices})

# Print the DataFrame
print(df)