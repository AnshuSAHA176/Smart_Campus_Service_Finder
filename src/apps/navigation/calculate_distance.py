from math import radians, sin, cos, sqrt, atan2

#Calulate distance function 
# Just private Current latitude and longitude
# and Destination Latitude and longitude 
def calculate_distance(lat1, lon1, lat2, lon2):

    R = 6371000  # meters

    lat1 = radians(lat1)
    lon1 = radians(lon1)

    lat2 = radians(lat2)
    lon2 = radians(lon2)

    delta_lat = lat2 - lat1
    delta_lon = lon2 - lon1

    a = (
        sin(delta_lat / 2) ** 2
        + cos(lat1)
        * cos(lat2)
        * sin(delta_lon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c
