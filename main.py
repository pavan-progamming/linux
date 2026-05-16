import requests

website = input("Enter webstie url: ")

try:
    response = requests.get(website)
    print(f"status code : {response.status_code}")
    if response.status_code == 200:
        print("website is working fine ")
    else :
        print("website has an error ")

except Exception as e:
    print("Error:",e)