import os


os.system("pip install requests")
os.system("clear")
import requests
import shutil

def banner():
    os.system("clear")

    
    width = shutil.get_terminal_size().columns
    width = max(40, width)

    
    border = "═" * (width - 2)

    
    def center(text):
        return text.center(width - 2)

    
    cyan = "\033[1;36m"
    green = "\033[1;32m"
    yellow = "\033[1;33m"
    reset = "\033[0m"

    
    logo = r"""
________     ____  ________________  _   __
   /  _/ __ \   / __ \/ ____/ ____/ __ \/ | / /
   / // /_/ /  / /_/ / __/ / /   / / / /  |/ /
 _/ // ____/  / _, _/ /___/ /___/ /_/ / /|  /
/___/_/      /_/ |_/_____/\____/\____/_/ |_/
"""

    
    print(cyan + "╔" + border + "╗")

    
    for line in logo.splitlines():
        print(cyan + "║" + line.center(width - 2) + "║")

    
    print(cyan + "║" + center("IP INFORMATION GATHERING TOOL") + "║")

    print("╠" + border + "╣")

    
    print(green + "║" + center("Author : Zakaria Ebne Mahmud") + "║")
    print(yellow + "║" + center("Team   : Bangladesh Cyber Squad") + "║")

   
    print(cyan + "╚" + border + "╝" + reset)


banner()


ip = input("\033[0;94mEnter Your Target IP:\033[0m")

req = requests.get("http://ip-api.com/json/" + ip)

print("\033[38;5;39m")
text = req.json()
print(f"Country : {text['country']}")
print(f"CountryCode :{text['countryCode']}")
print(f"Region : {text['regionName']}")
print(f"City : {text['city']}")
print(f"Location : {text['lat']},{text['lon']}")
print(f"Time Zone : {text['timezone']}")
print(f"ISP-Internet Service Provider : {text['isp']}")
print(f"Organization: {text['org']}")
print(f"Autonomous System : {text['as']}")
