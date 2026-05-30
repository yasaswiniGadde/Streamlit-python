def travel_minutes(distance_km):
    return int(distance_km)

def minutes_to_time(minutes):

    hrs = minutes // 60
    mins = minutes % 60

    return f"{hrs:02d}:{mins:02d}"