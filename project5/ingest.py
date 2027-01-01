import json, logging, os, time        # built-in tools
import requests                       # calls the API

logging.basicConfig(level=logging.INFO)          # show log messages

def fetch(url, attempts=3):
    for attempt in range(1, attempts + 1):       # try up to 3 times
        try:
            response = requests.get(url, timeout=10)  # don't wait forever
            response.raise_for_status()          # fail on error codes
            return response.json()               # convert to Python data
        except requests.RequestException as error:
            logging.warning("try %s failed: %s", attempt, error)
            if attempt == attempts:
                raise                            # give up
            time.sleep(2 ** attempt)             # wait 2s, then 4s

users = fetch("https://jsonplaceholder.typicode.com/users")
rows = [{"id": u["id"], "name": u["name"], "city": u["address"]["city"]}
        for u in users]                          # keep only needed fields

with open("project5/users.tmp", "w") as file:    # write a temporary file
    json.dump(rows, file, indent=2)
os.replace("project5/users.tmp", "project5/users.json")  # then swap it in
logging.info("saved %s users", len(rows))
