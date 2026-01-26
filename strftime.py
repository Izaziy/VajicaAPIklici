import requests
from datetime import datetime

# Pridobi seznam vseh držav
countries = requests.get("https://date.nager.at/api/v3/AvailableCountries").json()

results = {}

# Za vsako državo štetelj prazničke na delovni dan
for country in countries:
    code = country['countryCode']
    name = country['name']
    count = 0
    
    for year in range(2026, 2036):
        try:
            holidays = requests.get(f"https://date.nager.at/api/v3/PublicHolidays/{year}/{code}").json()
            for holiday in holidays:
                date = datetime.strptime(holiday['date'], "%Y-%m-%d")
                if date.weekday() < 5:  # ponedeljek (0) do petek (4)
                    count += 1
        except:
            pass
    
    results[name] = count


top = max(results, key=results.get)
print(f"Država z največ praznikov na delovni dan: {top}")
print(f"Število praznikov: {results[top]}")


import requests
from datetime import datetime

# Pridobi seznam vseh držav
countries = requests.get("https://date.nager.at/api/v3/AvailableCountries").json()

results = {}

# Za vsako državo štetelj prazničke na delovni dan
for country in countries:
    code = country['countryCode']
    name = country['name']
    count = 0
    
    for year in range(2026, 2027):
        
        holidays = requests.get(f"https://date.nager.at/api/v3/PublicHolidays/{year}/{code}").json()
        for holiday in holidays:
            date = datetime.strptime(holiday['date'], "%Y-%m-%d")
            if date.weekday() < 5:  # ponedeljek (0) do petek (4)
                count += 1

    
    results[name] = count


top = max(results, key=results.get)
print(f"Država z največ praznikov na delovni dan: {top}")
print(f"Število praznikov: {results[top]}")