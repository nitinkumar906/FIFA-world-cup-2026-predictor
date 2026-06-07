import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("API_KEY")
BASE_URL = "https://v3.football.api-sports.io"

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

# The name of your new fridge!
CACHE_FILE = "form_cache.json"

def get_team_form(team_name):
    # This function stays exactly the same as you wrote it.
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
    # 1. CHECK THE FRIDGE FIRST
    if os.path.exists(CACHE_FILE):
        print("🟢 Loading data from local cache... (0 API calls used!)")
        with open(CACHE_FILE, "r") as file:
            return json.load(file)
            
    # 2. IF FRIDGE IS EMPTY, CALL THE API
    print("🔴 Cache not found. Fetching fresh data from API...")
    all_form = {}
    for team_name in TEAM_IDS:
        print(f"Fetching form for {team_name}...")
        form, form_score = get_team_form(team_name)
        all_form[team_name] = {
            "form": form,
            "form_score": form_score
        }
        
    # 3. SAVE THE LEFTOVERS TO THE FRIDGE FOR NEXT TIME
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