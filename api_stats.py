import requests #likepostman retrives data from servers and bring data back 
import json #learnt something new #Lexical Parsing and how python loads Json data 
from dotenv import load_dotenv #window to open .env folder get the key without showing it to the world 
import os #used for cache for checking the cache in Operating system aka memory of computer

load_dotenv()
API_KEY = os.getenv("API_KEY") #gets the key from .env folder 
BASE_URL = os.getenv("BASE_URL") #wanted to pratice how .env and everything works have hidden the URL https://v3.football.api-sports.io

headers = {
    "x-apisports-key": API_KEY 
}

TEAM_IDS = {
    "England":     10,
    "France":      2,
    "Brazil":      6,
    "Argentina":   26,
    "Germany":     25,
    "Spain":       9,
    "Portugal":    27,
    "Netherlands": 1118,
    "Belgium":     1,
}  

'''
code used to find the TEAM_IDS  Post comparing the code in Python it was easy to get the Team ID's will work on getting all together 
def get_team_form(team_name):
    # Step 1: Hit the API
    search_url = f"{BASE_URL}/teams"
    params = {"search": team_name}
    
    response = requests.get(search_url, headers=headers, params=params)
    data = response.json()
    
    # Step 2: Make Python dig through the boxes to find the ID
    team_id = data["response"][0]["team"]["id"]
    
    print(f"Success! The official ID for {team_name} is: {team_id}")
    return team_id

get_team_form("England")
'''


# The name of your new folder where you are saving your result as API limit is 100 per day 
CACHE_FILE = "form_cache.json" #constant here hence capital used stores the search in cache file 

def get_team_form(team_name):
    # It only gets called if the cache is empty!
    team_id = TEAM_IDS[team_name]
    url = f"{BASE_URL}/fixtures"
    params = {
        "team": team_id,
        "season": 2024
    }
    response = requests.get(url, headers=headers, params=params)
    data = response.json()
    
    fixtures = data["response"]
    finished = [f for f in fixtures if f["fixture"]["status"]["short"] == "FT" 
                or f["fixture"]["status"]["short"] in ["AET", "PEN"]]
    
    finished.sort(key=lambda x: x["fixture"]["timestamp"])
    last_5 = finished[-5:]
    
    form = []
    form_score = 0
    for match in last_5:
        teams = match["teams"]
        if teams["home"]["id"] == team_id:
            result = teams["home"]["winner"]
        else:
            result = teams["away"]["winner"]
        
        if result == True:
            form.append("W")
            form_score += 3
        elif result == False:
            form.append("L")
        else:
            form.append("D")
            form_score += 1
            
    return form, form_score

def get_all_teams_form():
    # 1. CHECK THE cache file FIRST
    if os.path.exists(CACHE_FILE):
        print("Loading data from local cache... (0 API calls used!)")
        with open(CACHE_FILE, "r") as file:
            return json.load(file)
            
    # 2. IF Cache file IS EMPTY, CALL THE API
    print("Cache not found. Fetching fresh data from API...")
    all_form = {}
    for team_name in TEAM_IDS:
        print(f"Fetching form for {team_name}...")
        form, form_score = get_team_form(team_name)
        all_form[team_name] = {
            "form": form,
            "form_score": form_score
        }
        
    # 3. SAVE THE LEFTOVERS TO THE cache file FOR NEXT TIME
    with open(CACHE_FILE, "w") as file:
        json.dump(all_form, file, indent=4)
        print("Data successfully saved to form_cache.json!")
        
    return all_form

# --- Run the Code ---
all_data = get_all_teams_form()

print("\n--- Current Form Data ---")
for team, data in all_data.items():
    print(f"{team}: {data['form']} | Score: {data['form_score']}")

# def check_quota():
#     response = requests.get(f"{BASE_URL}/status", headers=headers)
#     data = response.json()
#     used = data["response"]["requests"]["current"]
#     limit = data["response"]["requests"]["limit_day"]
#     print(f"API calls used today: {used}/{limit}")

# check_quota()