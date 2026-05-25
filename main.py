print("==============================================")
print(" Welcome to the AI-Based Movie Recommendation System ")
print("==============================================")

movies = [
    ["Inception", "Sci-Fi", 9.0, 13],
    ["Interstellar", "Sci-Fi", 8.8, 13],
    ["Avengers: Endgame", "Action", 8.5, 13],
    ["Spider-Man: No Way Home", "Action", 8.3, 10],
    ["John Wick", "Action", 8.1, 18],
    ["Frozen", "Animation", 7.5, 5],
    ["Toy Story", "Animation", 8.0, 5],
    ["The Lion King", "Animation", 8.5, 5],
    ["The Conjuring", "Horror", 7.9, 18],
    ["It", "Horror", 7.3, 18]
]

user_name = input("\nEnter your name: ")
user_age = int(input("Enter your age: "))
preferred_genre = input("Enter your preferred genre (Action/Sci-Fi/Animation/Horror): ")
user_mood = input("Enter your mood (Happy/Excited/Relaxed/Scary): ")

recommended_movies = []

for movie in movies:

    movie_name = movie[0]
    movie_genre = movie[1]
    movie_rating = movie[2]
    minimum_age = movie[3]

    if preferred_genre.lower() == movie_genre.lower():

        if user_age >= minimum_age:

            if movie_rating >= 8.0:
                recommended_movies.append(movie_name)

print("\nMood-Based Suggestions:")

if user_mood.lower() == "happy":
    print("You may enjoy Animation movies.")

elif user_mood.lower() == "excited":
    print("You may enjoy Action movies.")

elif user_mood.lower() == "relaxed":
    print("You may enjoy Sci-Fi movies.")

elif user_mood.lower() == "scary":
    print("You may enjoy Horror movies.")

else:
    print("No special mood recommendations available.")

print("\n==============================================")
print(" Recommended Movies for", user_name)
print("==============================================")

if len(recommended_movies) > 0:

    for movie in recommended_movies:
        print("•", movie)

else:
    print("Sorry! No movies available for your age or genre.")

print("\nTotal Recommended Movies:", len(recommended_movies))

print("\nThank you for using the system!")