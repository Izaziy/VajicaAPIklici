import requests

koordinate = [
    {"ime": "Ljubljana", "lat": 46.05, "lon": 14.51},
    {"ime": "London", "lat": 51.51, "lon": -0.13},
    {"ime": "New York", "lat": 40.71, "lon": -74.01},
    {"ime": "Tokyo", "lat": 35.68, "lon": 139.69},
    {"ime": "Sydney", "lat": -33.87, "lon": 151.21},
    {"ime": "Kairo", "lat": 30.04, "lon": 31.24},
    {"ime": "São Paulo", "lat": -23.55, "lon": -46.63},
    {"ime": "Mumbai", "lat": 19.08, "lon": 72.88}
]

# 1: Poišči mesto z najvišjo maksimalno temperaturo v naslednjih 7 dneh
# Namig: Uporabi max() na ["daily"]["temperature_2m_max"]
max_temp = -float('inf')
max_temp_mesto = ""

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    

    dnevni_podatki = odgovor.get("daily", {})
    temperature_max = dnevni_podatki.get("temperature_2m_max", [])
    
    if temperature_max:
        najvisja_temp = max(temperature_max)
        if najvisja_temp > max_temp:
            max_temp = najvisja_temp
            max_temp_mesto = k["ime"]


print(f"Mesto z najvišjo temperaturo v naslednjih 7 dneh je {max_temp_mesto} s temperaturo {max_temp}C.")

# 2: Katero mesto bo imelo največ padavin skupaj v naslednjih 7 dneh?
# Namig: Seštej vse vrednosti v ["daily"]["precipitation_sum"]
max_padavine = 0
max_padavine_mesto = ""

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    padavine = dnevni_podatki.get("precipitation_sum", [])
    
    if padavine:
        skupne_padavine = sum(padavine)
        if skupne_padavine > max_padavine:
            max_padavine = skupne_padavine
            max_padavine_mesto = k["ime"]


print(f"Mesto z največ padavinami v naslednjih 7 dneh je {max_padavine_mesto} s skupnimi padavinami {max_padavine}")

# 3: Najdi najhladneje mesto v naslednjih 7 dneh
# Namig: Nekatera mesta lahko nimajo podatkov, preveri dolžino seznama!
min_temp = float('inf')
min_temp_mesto = ""

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    temperature_min = dnevni_podatki.get("temperature_2m_min", [])
    
    if temperature_min:
        najnizja_temp = min(temperature_min)
        if najnizja_temp < min_temp:
            min_temp = najnizja_temp
            min_temp_mesto = k["ime"]

print(f"Mesto z najnižjo temperaturo v naslednjih 7 dneh je {min_temp_mesto} s temperaturo {min_temp}C.")


# 4: Poišči mesto z največjim temperaturnim razponom (max - min) za prvi dan
# Namig: Uporabi indeks [0] za prvi dan napovedi
max_razpon = 0
max_razpon_mesto = ""

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    temperature_max = dnevni_podatki.get("temperature_2m_max", [])
    temperature_min = dnevni_podatki.get("temperature_2m_min", [])
    
    if temperature_max and temperature_min:
        razpon = temperature_max[0] - temperature_min[0]
        if razpon > max_razpon:
            max_razpon = razpon
            max_razpon_mesto = k["ime"]

print(f"Mesto z največjim temperaturnim razponom za prvi dan je {max_razpon_mesto} s razponom {max_razpon}°C.")

# 5: Izpiši vsa mesta, kjer bo jutri padalo (precipitation_sum[1] > 0)
# Namig: Jutri je na indeksu [1], danes je [0]
padajoča_mesta = []

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    padavine = dnevni_podatki.get("precipitation_sum", [])
    
    if len(padavine) > 1 and padavine[1] > 0:
        padajoča_mesta.append(k["ime"])

print(f"Mesta, kjer bo jutri padalo: {', '.join(padajoča_mesta)}")

# 6: Koliko mest bo imelo jutri maksimalno temperaturo nad 20°C?
# Namig: Preštej mesta, kjer je temperature_2m_max[1] > 20
mesta_nad_20 = 0

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    temperature_max = dnevni_podatki.get("temperature_2m_max", [])
    
    if len(temperature_max) > 1 and temperature_max[1] > 20:
        mesta_nad_20 += 1

print(f"Mest z jutri maksimalno temperaturo nad 20°C: {mesta_nad_20}")

# 7: Katero mesto ima najhitrejši veter v naslednjih 7 dneh? Izpiši tudi hitrost vetra.
# Namig: Preveri max() vrednost v ["daily"]["wind_speed_10m_max"]
max_veter = 0
max_veter_mesto = ""

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    veter = dnevni_podatki.get("wind_speed_10m_max", [])
    
    if veter:
        max_veter_mesto_temp = max(veter)
        if max_veter_mesto_temp > max_veter:
            max_veter = max_veter_mesto_temp
            max_veter_mesto = k["ime"]

print(f"Mesto z najhitrejšim vetrom je {max_veter_mesto} s hitrostjo {max_veter} km/h.")

# 8: V katerem mestu je najdaljši dan (razlika med zahodom in vzhodom sonca)?
# Namig: Uporabi DateTime https://www.w3schools.com/python/python_datetime.asp
from datetime import datetime

max_dolzina_dneva = 0
max_dolzina_dneva_mesto = ""

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    vzhod = dnevni_podatki.get("sunrise", [])
    zahod = dnevni_podatki.get("sunset", [])
    
    if vzhod and zahod:
        vzhod_cas = datetime.fromisoformat(vzhod[0])
        zahod_cas = datetime.fromisoformat(zahod[0])
        dolzina_dneva = (zahod_cas - vzhod_cas).total_seconds() / 3600
        if dolzina_dneva > max_dolzina_dneva:
            max_dolzina_dneva = dolzina_dneva
            max_dolzina_dneva_mesto = k["ime"]

print(f"Mesto z najdaljšim dnem je {max_dolzina_dneva_mesto} s trajanjem {max_dolzina_dneva:.2f} ur.")

# 9: Ugotovi, koliko mest bo v naslednjih 7 dneh brez padavin
# Namig: Preveri, če ima mesto vsaj eno ničlo v precipitation_sum
mesta_brez_padavin = 0

for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    padavine = dnevni_podatki.get("precipitation_sum", [])
    
    if padavine and all(p == 0 for p in padavine):
        mesta_brez_padavin += 1

print(f"Mest brez padavin v naslednjih 7 dneh: {mesta_brez_padavin}")

# 10: Poljubna naloga! - Povprečna temperatura za vsako mesto v naslednjih 7 dneh
print("\nPovprečne temperature za vsako mesto:")
for k in koordinate:
    lat = k["lat"]
    lon = k["lon"]
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max,sunrise,sunset&timezone=auto"
    odgovor = requests.get(url).json()
    
    dnevni_podatki = odgovor.get("daily", {})
    temperature_max = dnevni_podatki.get("temperature_2m_max", [])
    temperature_min = dnevni_podatki.get("temperature_2m_min", [])
    
    if temperature_max and temperature_min:
        povprecna_temp = sum([(ma + mi) / 2 for ma, mi in zip(temperature_max, temperature_min)]) / len(temperature_max)
        print(f"  {k['ime']}: {povprecna_temp:.2f}°C")