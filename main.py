from geopy.geocoders import  Nominatim

geoocator = Nominatim(user_agent="geo_app")
location = geoocator.geocode("Dhaka University")
print("Address: ",location.address)
print("Cordinates: ",(location.latitude,location.longitude))