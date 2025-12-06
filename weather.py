import requests
#dodawanie naszego klucza API
api_key='8149bfa9733c403c82c81145250612'
city='Warszawa'

#utworzenie zapytania do API OpenWeatherMap
url=f'http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}&aqi=yes'

#zapytanie GET i pobieranie danych w formacie JSON
response=requests.get(url)
response=response.json()

print(response)