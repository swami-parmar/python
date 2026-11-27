
# SESSION 14 - Dynamic Nested Dictionary Creation

# TASK 1 - Flipkart Shopping Cart

cart = {}

cart["Swapnil"] = {
    "Mobile": {"name": "Samsung", "quantity": 1, "price": 15000},
    "Laptop": {"name": "HP Laptop", "quantity": 1, "price": 45000}
}

cart["Rahul"] = {
    "Shoes": {"name": "Nike Shoes", "quantity": 2, "price": 3000},
    "Watch": {"name": "Smart Watch", "quantity": 1, "price": 2000}
}

print("TASK 1 - Flipkart Cart")
print(cart)


# TASK 2 - Spotify Playlist

def add_song_to_playlist(playlists, user, playlist_name, song_title, artist):

    playlists.setdefault(user, {})
    playlists[user].setdefault(playlist_name, [])

    song = {
        "title": song_title,
        "artist": artist
    }

    playlists[user][playlist_name].append(song)


playlists = {}

add_song_to_playlist(playlists, "Swapnil", "Chill", "Perfect", "Ed Sheeran")
add_song_to_playlist(playlists, "Swapnil", "Chill", "Memories", "Maroon 5")
add_song_to_playlist(playlists, "Rahul", "Party", "Believer", "Imagine Dragons")

print("\nTASK 2 - Spotify Playlist")
print(playlists)


# TASK 3 - IPL Cricket Scores

ipl_scores = {}

ipl_scores["CSK"] = {
    "Ruturaj": 75,
    "Dhoni": 30,
    "Jadeja": 45
}

ipl_scores["MI"] = {
    "Rohit": 85,
    "Surya": 60,
    "Hardik": 40
}

print("\nTASK 3 - IPL Scores")
print(ipl_scores)

print("Rohit Runs:", ipl_scores["MI"]["Rohit"])


# TASK 4 - Zomato Orders

orders = {}

def add_order(orders, order_id, restaurant, items, total):

    orders[order_id] = {
        "restaurant": restaurant,
        "items": items,
        "total": total
    }


def update_total(orders, order_id, new_total):

    if order_id in orders:
        orders[order_id]["total"] = new_total
    else:
        print("Order not found")


add_order(orders, "101", "Dominos", ["Pizza", "Burger"], 500)
add_order(orders, "102", "McDonalds", ["Fries", "Coke"], 250)

update_total(orders, "101", 600)

print("\nTASK 4 - Zomato Orders")
print(orders)


# TASK 5 - Fix KeyError using setdefault()

playlists = {
    "user1": {
        "Favourites": ["Song1", "Song2"]
    }
}

playlists.setdefault("user2", {})
playlists["user2"].setdefault("Chill", [])

playlists["user2"]["Chill"].append("Song3")

print("\nTASK 5 - Fixed Playlist")
print(playlists)
