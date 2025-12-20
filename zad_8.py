import urllib.request
import json
import argparse


class Brewery:
    def __init__(self, id: str, name: str, brewery_type: str,
                 address_1: str, address_2: str, address_3: str,
                 city: str, state_province: str, postal_code: str,
                 country: str, longitude: float, latitude: float,
                 phone: str, website_url: str, state: str, street: str):

        self.id = id
        self.name = name
        self.brewery_type = brewery_type
        self.address_1 = address_1
        self.address_2 = address_2
        self.address_3 = address_3
        self.city = city
        self.state_province = state_province
        self.postal_code = postal_code
        self.country = country
        self.longitude = longitude
        self.latitude = latitude
        self.phone = phone
        self.website_url = website_url
        self.state = state
        self.street = street

    def __str__(self):
        return f'''
ID: {self.id},
NAME: {self.name},
BREWERY TYPE: {self.brewery_type},
ADDRESS 1: {self.address_1},
ADDRESS 2: {self.address_2},
ADDRESS 3: {self.address_3},
CITY: {self.city},
STATE PROVINCE: {self.state_province},
POSTAL CODE: {self.postal_code},
COUNTRY: {self.country},
LONGITUDE: {self.longitude},
LATITUDE: {self.latitude},
PHONE: {self.phone},
WEBSITE URL: {self.website_url},
STATE: {self.state},
STREET: {self.street}
'''


request = urllib.request.Request(
    "https://api.openbrewerydb.org/v1/breweries?per_page=20")
with urllib.request.urlopen(request) as response:
    data = response.read()
    data = json.loads(data.decode('ascii'))

breweries = []

for i in range(20):
    breweries.append(Brewery(*data[i].values()))

parser = argparse.ArgumentParser(prog='ProgramName')
parser.add_argument('-c', '--city')
args = parser.parse_args()

for i in breweries:
    if i.city == args.city or args.city is None:
        print(i)
