import requests

url = "https://restcountries.com/v3.1/all?fields=name"
odgovor = requests.get(url)
drzave = odgovor.json()

# 1: Poišči državo z največ sosedi (borders)
# Namig: Nekatere države so otoki in nimajo ključa "borders"!
call = requests.get("https://restcountries.com/v3.1/all?fields=name,borders,languages,population,continents,timezones").json()
for c in call:
    print(c["name"]["common"])
    print(c.get("borders", []))
    print("-"*50)
max_borders = 0
country_with_most_borders = None
for country in call:
    borders = country.get("borders", [])
    if len(borders) > max_borders:
        max_borders = len(borders)
        country_with_most_borders = country["name"]["common"]

print(f"Država z največ sosedi: {country_with_most_borders} ({max_borders} sosedov)")

# 2: Poišči države kjer govorijo največ jezikov (languages)
# Namig: Nekatere države nimajo ključa "languages"
for c in call:
    print(c["name"]["common"])
    print(c.get("languages", []))
    print("-"*50)
max_languages = 0
country_with_most_languages = None
for country in call:
    languages = country.get("languages", [])
    if len(languages) > max_languages:
        max_languages = len(languages)
        country_with_most_languages = country["name"]["common"]

print(f"Država z največ jezikov: {country_with_most_languages} ({max_languages} jezikov)")

# 3: Izračunaj povprečno število prebivalcev (population) po celinah (continents)
# Namig: Vedno preveri, če je population večji od 0
populacija=0
st_drzav=0
for country in call:
    populacija+=country.get("population", 0)>0
    st_drzav+=1
    povprecje=populacija/st_drzav
print(f"Povprečje prebivalcev po celinah: {povprecje}")


# 4: Poišči državo z največ časovnimi pasovi (timezones)
# Namig: Vsaka država ima vsaj en timezone
for c in call:
    print(c["name"]["common"])
    print(c.get("timezones", []))
    print("-"*50)
max_timezones = 0
country_with_most_timezones = None
for country in call:
    timezones = country.get("timezones", [])
    if len(timezones) > max_timezones:
        max_timezones = len(timezones)
        country_with_most_timezones = country["name"]["common"]

print(f"Država z največ časovnih pasov: {country_with_most_timezones} ({max_timezones} časovnih pasov)")
# 5: Izpiši vse države, ki imajo v imenu presledek
# Namig: Uporabi ["name"]["common"] za ime države
print("Države s predsledkom:")
for country in call:
    country_name = country["name"]["common"]
    if " " in country_name:
        print(country_name)

# 6: Izpiši število držav, ki imajo za uradni jezik angleščino
print("Države z uradnim jezikom ang:")
for country in call:
    languages = country.get("languages", {})
    if "eng" in languages:
        print(country["name"]["common"])

# 7: V katerem časovnem pasu (timezone) je največ držav?
# Namig: Ena država ima lahko več timezone-ov
timezone_count = {}
for country in call:
    timezones = country.get("timezones", [])
    for tz in timezones:
        timezone_count[tz] = timezone_count.get(tz, 0) + 1

max_timezone_count = max(timezone_count.values())
most_common_timezone = [tz for tz, count in timezone_count.items() if count == max_timezone_count][0]
print(f"Največ držav v časovnem pasu: {most_common_timezone} ({max_timezone_count} držav)")

# 8: Katera črka se največkrat pojavi kot prva črka v imenu države?
# Namig: Za ime uporabi ["name"]["common"].lower()
first_letter_count = {}
for country in call:
    name = country["name"]["common"].lower()
    first_letter = name[0]
    first_letter_count[first_letter] = first_letter_count.get(first_letter, 0) + 1

max_first_letter_count = max(first_letter_count.values())
most_common_first_letter = [letter for letter, count in first_letter_count.items() if count == max_first_letter_count][0]
print(f"Največkrat prva črka v imenu države: {most_common_first_letter} ({max_first_letter_count} pojavov)")
print("Te države so:")
for country in call:
    name=country["name"]["common"]
    if name.lower().startswith(most_common_first_letter):
        print(name)
# 9: Katera država ima najdaljše ime?
max_name_lenghth=0
longest=None
for country in call:
    name=country["name"]["common"]
    if len(name)>max_name_lenghth:
        max_name_lenghth=len(name)
        longest=name
print(f"Država z najdalšim imenom: {longest} ({max_name_lenghth})")
# 10: Izračunaj še eno statistiko po želji
# Država z 0 sosedi
print("Države brez sosedov:")
anbengaanker=0
for country in call:
    borders=country.get("borders", [])
    if len(borders)==0:
        print(country["name"]["common"])
        anbengaanker+=1
print(f"Nobenega soseda ima {anbengaanker} držav")
