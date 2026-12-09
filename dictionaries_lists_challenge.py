# ---------- Part 1: Lists on their own ----------
# Start with a plain list of genres:
#     genres = ["Sci-Fi", "Fantasy", "Non-Fiction"]
# 1a. Print the FIRST genre, then the LAST genre (use indexes).
# 1b. Add "Mystery" to the end with .append().
# 1c. Print how many genres are in the list now (use len()).
# 1d. Revision: use if / else to print whether "Fantasy" is in the list.
# Lesson: a list is an ordered collection - you reach items by position,
#         and it can grow.

genres = ["Sci-Fi", "Fantasy", "Non-Fiction"]
 
print(genres[0])
print(genres[-1])
 
genres.append("Mystery")
print(len(genres))

in_list_message = "Fantasy is in this list"

if "Fantasy" in genres:
    print(in_list_message)
else:
    print("fantasy is not in this list")


# ---------- Part 2: Dictionaries on their own ----------
# Now describe ONE book as a dictionary:
#     book = {"title": "Dune", "genre": "Sci-Fi", "pages": 412}
# 2a. Print the book's title (look it up by its key, not a position).
# 2b. Add a new key "finished" with the value False.
# 2c. The page count was wrong - update "pages" to 420.
# 2d. Revision: use if / else to print whether "rating" is a key in book.
# Lesson: a dict is labelled data - you look things up by name, and you
#         can add or change entries after creating it.

book = {"title": "Dune", "genre": "Sci-Fi", "pages": 412}
 
print(book["title"])

book["finished"] = False 
book["pages"] = 420
 
if "rating" in book:
    print("Rating is in the book")
else:
    print("Rating is not in the book")


# A dictionary value can itself be a list. Give the book some tags:
#     book["tags"] = ["space", "desert", "classic"]
# 3a. Print the FIRST tag. (Reach in step by step: dict -> key -> index.)
# 3b. Append "epic" to the tags list.
# 3c. Print how many tags the book now has.
# Lesson: nesting is just one structure stored inside another. You unwrap
#         it one layer at a time.

book["tags"] = ["space", "desert", "classic"]

book = {'title': 'Dune', 'genre': 'Sci-Fi', 'pages': 420, 'finished': False,
        'tags': ['space', 'desert', 'classic']}

book["tags"][0]

book["tags"].append("epic")

print(len(book['tags']))

shelf = [{"title": "Dune", "genre": "Sci-Fi", "pages": 412},
         {"title": "The Hobbit", "genre": "Fantasy", "pages": 310, "finished": True},
         {"title": "Sapiens", "genre": "Non-Fiction", "pages": 498, "finished": True}]

# ---------- Part 4: The payoff - a list of dictionaries ----------
# If one book is a dict, a whole shelf is a LIST of dicts. Make two more
# books and put all three in a list called `books`:
#     book2 = {"title": "The Hobbit", "genre": "Fantasy",
#              "pages": 310, "finished": True}
#     book3 = {"title": "Sapiens", "genre": "Non-Fiction",
#              "pages": 498, "finished": True}
#     books = [book, book2, book3]
# 4a. Loop over `books` and print each book's title.
# 4b. In the same loop, use if / else to print "finished" or "to read"
#     for each book (look at the "finished" value).
# Lesson: a list of dictionaries is THE shape data arrives in. You just
#         hand-built a tiny dataset - exactly what a spreadsheet's rows and
#         columns are, long before you ever load it with a library.
