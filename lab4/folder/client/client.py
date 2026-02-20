import requests
import time

time.sleep(4)  # wait for server to fully start

num = int(input("Enter a number: "))

url = "http://server:5000/square"

response = requests.post(url, json={"number": num})

print("✅ Server processed result:", response.json())
