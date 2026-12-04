trip_summary=("ubergo","chennai","airport",450.00,"completed")
print(trip_summary)

print(trip_summary[1])

for item in trip_summary:
    print(item)

print(trip_summary.count("completed"))
print(trip_summary.index("airport")) 


#immutable
#trip_summary[1]='karur' #not update,append,remove,insert,pop,reverse,upper

#tuple slicing
print("top 2 trip_summary",trip_summary[0:2])

#tuple iteration
for trip in trip_summary:
    print(trip)

for organise in trip_summary:
    print(organise ,"by Hari")

    

