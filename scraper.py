from bs4 import BeautifulSoup
import requests
from retry import retry
from time import sleep
import time



url = "http://10.2.1.111//FSASPortal/Pages/ScreenView.aspx?location=-1&limit=45&fsize=25&refresh=1"
session = requests.Session()
STATUS_FILE = "logs/app_status.txt"

@retry(delay=3)
def scraper():
    result = session.get(url, headers={"Connection": "Keep-Alive"})
    soup = BeautifulSoup(result.text, "lxml")
    table = soup.find("table")
    with open("templates/fsastable.html", "w") as feed:
        feed.write(str(table))
    return table

def heartbeat():
    with open(STATUS_FILE, "w") as f:
        f.write(str(time.time()))

while 1:
    try:
        scraper()
        heartbeat()
    except Exception as e:
        print(e)
    sleep(1)
    