trip={
    "trip_id": "UB12345",
    "pickup": "Chennai Central",
    "drop": ["Airport","Thambaram","Guindy"],
    "fare": 530.50,
    "driver": "Ravi",
    "status": "completed",
    "trip_id": "UB123456"
}
print(trip["pickup"])

print(trip.get("chennai"))

print(trip.keys())
print(trip.values())

for key,value in trip.items():
    print(key,":",value)

trip.update({"car_model": "suzuki"})
print(trip)
trip.update({"car_model":"ford"})
print(trip)

trip.pop("status")
print(trip)

for k,v in trip.items():
    print(k,":",v)

print(trip["drop"][1])

for location in trip["drop"]:
    print(location)


trips={
   "UB001" :{"trip_id":"UB001","Pickup":"Chennai","drop":"Airport","fare":430},
   "UB002": {"trip_id":"UB002","Pickup":"Tambaram","drop":"central","fare":330},
   "UB003" :{"trip_id":"UB001","Pickup":"T-nagar","drop":"velachery","fare":430}
}

"""for trip in trips:
    print(trip["trip_id"])"""

"""print("UB001 fare", trips["UB001"]["fare"])
"""
for trips1_id, details in trips.items():
    print(trips1_id)
    print(details["Pickup"],"->",details["drop"])
