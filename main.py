# import pandas as pd
# import requests
# from bs4 import BeautifulSoup
#
# web = 'https://en.wikipedia.org/wiki/2014_FIFA_World_Cup'
# response = requests.get(web)
# content = response.text
# soup = BeautifulSoup(content,'lxml')
# matches = soup.find_all('div',class_='footballbox')
# home = []
# score = []
# away = []
# for match in matches:
#     home.append(match.find('th',class_='fhome').get_text())
#     score.append(match.find('th',class_='fscore').get_text())
#     away.append(match.find('th',class_='faway').get_text())
#
# dict_football = { 'home':home, 'score':score, 'away':away}
# df_football = pd.DataFrame(dict_football)
# df_football['year'] = 2014
#
# df_football.to_csv('fifa_worldcup_historical_data.csv', index=False)


import pandas as pd
import requests
from bs4 import BeautifulSoup
import time

years = [
    1930, 1934, 1938,
    1950, 1954, 1958,
    1962, 1966, 1970,
    1974, 1978, 1982,
    1986, 1990, 1994,
    1998, 2002, 2006,
    2010, 2014, 2018,
    2022
]

all_matches = []

headers = {
    "User-Agent": "Mozilla/5.0"
}

for year in years:

    url = f"https://en.wikipedia.org/wiki/{year}_FIFA_World_Cup"

    print(f"Scraping {year}...")

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print(f"Failed for {year}")
        continue

    soup = BeautifulSoup(response.text, "lxml")

    matches = soup.find_all("div", class_="footballbox")

    for match in matches:

        home_team = match.find("th", class_="fhome")
        score = match.find("th", class_="fscore")
        away_team = match.find("th", class_="faway")

        if home_team and score and away_team:

            all_matches.append({
                "Year": year,
                "Home Team": home_team.get_text(strip=True),
                "Score": score.get_text(strip=True),
                "Away Team": away_team.get_text(strip=True)
            })

    time.sleep(1)

df = pd.DataFrame(all_matches)

print(df.head())
print(f"\nTotal matches scraped: {len(df)}")

df.to_csv("world_cup_matches_1930_2022.csv", index=False)

print("CSV saved successfully!")