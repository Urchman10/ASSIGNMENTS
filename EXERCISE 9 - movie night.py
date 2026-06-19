# Movie shortlists (Lists of 8 movies)
my_movies = ["LOndon HAs Fallen", "True lies", "Interstellar", "Gladiator", "Dune", "Avatar", "Memento", "Se7en"]
friend1_movies = ["True lies", "Dune", "Avatar", "Star Wars", "Toy Story", "First blood", "Gladiator", "Coco"]
friend2_movies = ["LOndon HAs Fallen", "True lies", "Dune", "Whiplash", "Parasite", "Gladiator", "First blood", "Amelie"]

# Convert lists to sets
me = set(my_movies)
f1 = set(friend1_movies)
f2 = set(friend2_movies)

# 1. Movies all three agree on
all_three_agree = me & f1 & f2

# 2. Movies ONLY you want (In your set, but not in either friend's set)
only_me = me - (f1 | f2)

# 3. Movies only two people want
me_and_f1_only = (me & f1) - f2
me_and_f2_only = (me & f2) - f1
f1_and_f2_only = (f1 & f2) - me

# 4. Best "compromise pick" ranked by most agreed-upon
# Combine all movies and count how many lists they appear in
all_nominated_movies = list(me | f1 | f2)
compromise_rankings = []

for movie in all_nominated_movies:
    votes = (movie in me) + (movie in f1) + (movie in f2)
    compromise_rankings.append((movie, votes))

# Sort movies by votes descending (highest votes first)
compromise_rankings.sort(key=lambda x: x[1], reverse=True)

# --- Print Results ---
print(f"Movies everyone agrees on: {all_three_agree}")
print(f"Movies only I want: {only_me}\n")

print("Movies wanted by exactly two people:")
print(f"  - Me & Friend 1 only: {me_and_f1_only}")
print(f"  - Me & Friend 2 only: {me_and_f2_only}")
print(f"  - Friend 1 & Friend 2 only: {f1_and_f2_only}\n")

print("Compromise Pick Leaderboard (Ranked by agreement count):")
for movie, votes in compromise_rankings:
    print(f"  - {movie}: {votes} vote(s)") 