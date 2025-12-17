import requests

with open("websites.txt", "r") as f:
    read_website=f.read()
    individual_website=read_website.split("\n")
    print(individual_website)

for websites in individual_website:
    try:
        ping_website=requests.get(websites)
        status_code=ping_website.status_code
        if status_code==200:
           print(f"✅ {websites} is Online \n Status Code: {status_code}")
        else:
            print(f"⚠️ {websites} is reachable but not OK \n Status Code: {status_code}")
    except requests.exceptions.RequestException:
        print(f"❌ {websites}, Failed to Connect")