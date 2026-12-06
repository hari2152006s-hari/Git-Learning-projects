#Hash table for games and studios
my_games_Collection = {
    "Red dead redemption 2 ":"Rockstar studio ",
    "hogwarts Legacy ":"Avalanche studios ",        #The games and studio hash table
    "batman games":"Rocksteady studios ",
}

key = my_games_Collection.keys()
print(key)
value = my_games_Collection.values()                #Get key and value from hash table
print(value)

my_games_Collection.items()                         #Get items in hash table
print(my_games_Collection)

my_games_Collection.update({"gta6":"Rockstar studio "})  # Update new game in my collection
print(my_games_Collection)


            #HashTable data structure series continue with oop Customizable version