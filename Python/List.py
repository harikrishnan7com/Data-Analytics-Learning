playlist= ["Shape of You","Naa Ready", "Believer","Tum Hi ho"]
favourite_food=["Pizza","Burger","Dosa","Biryani"]
recent_location=["Home","Airport","work","Mall"]


#print("spotify playlist:", playlist)
#print("Zomato food:", favourite_food)
#print("Uber Locations:", recent_location)

#list methods

playlist.append("Onestar onemoon")
print("after append",playlist)

playlist.insert(1,"song-hari")
print("after insert",playlist)

playlist.remove("Naa Ready")
print("after remove",playlist)

playlist.pop()
print("after pop",playlist)

playlist.reverse()
print("after rever",playlist)

print("count", playlist.count("Believer"))

#list slicing

print("top 2 songs",playlist[0:2])

print("last 2 location", recent_location[-2:])

#list iteration

for food in favourite_food:
    print("all food", food.upper())

for song in playlist:
    print(song+ "  by Hari ")

#check if item exists

if "dosa" in favourite_food:
    print("yes")
else:
    print("no")

#update

favourite_food[1]="shawarma"
print(favourite_food)

#all datatype
mixed=["Hari",23,1.78]

for a in mixed:
    print(a)

#index positon enumerate()
for i,location in enumerate(recent_location):
    print(f"location {i} : {location}")

#mutable