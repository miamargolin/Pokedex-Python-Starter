

import json

with open("Jikan.json", "r", encoding="utf-8") as f:
    data = json.load(f)

anime_list = data["data"]   # a list of 25 anime (each one is a dictionary)


# ------------------------------------------------------------
# Q1. Filtering and counting
# Print the title and score of every anime with a score
# greater than 9.0. Then print how many there were.
# ------------------------------------------------------------

""" count = 0

for anime in anime_list:
    score = anime.get("score")

    if score > 9.0:
        print (anime["title"],score)
        count +=1
print(f"Number of anime: {count}" ) """


# ------------------------------------------------------------
# Q2. Accumulator
# Calculate and print the average score of all the anime
# in the list. Round the answer to 2 decimal places.
# ------------------------------------------------------------

""" total = 0
count = 0

for anime in anime_list:
    score = anime.get("score")

    if anime is not None:
        total += score
        count+= 1

average = total / count
print(round(average, 2)) """



# ------------------------------------------------------------
# Q3. Finding the maximum
# Print the title and episode count of the anime that has the
# most episodes.
# Hint: look closely at the "episodes" values. Does every
# anime have a number?
# ------------------------------------------------------------

""" max_e = 0 
longest = ""

for anime in anime_list:
    episodes = anime.get("episodes")

    if episodes is not None:
        if episodes > max_e:
            max_e = episodes
            longest = anime["title"]
print (longest, max_e) """
 

# ------------------------------------------------------------
# Q4. Nested lists
# Each anime has a "genres" list. Each item in that list is a
# dictionary with a "name" key (for example, "Comedy").
# Print the title of every anime that has the genre "Comedy".
# ------------------------------------------------------------

for anime in anime_list:
    for genre in anime.get("genres", []):
        if genre.get("name") == "Comedy":
            print(anime["title"])
            break 



