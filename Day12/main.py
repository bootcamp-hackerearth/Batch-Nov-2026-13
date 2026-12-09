from special_methods import Money, Vector, Playlist


# Money demonstration
print("----- MONEY -----")

m1 = Money(500)
m2 = Money(200)
m3 = Money(500)

print(str(m1))
print(repr(m1))

print("Equal:", m1 == m3)
print("Less than:", m2 < m1)

money_list = [m1, m2, m3]

sorted_money = sorted(money_list)

print("Sorted Money:")
for money in sorted_money:
    print(money)


# Vector demonstration
print("\n----- VECTOR -----")

v1 = Vector(10, 20)
v2 = Vector(5, 10)

print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Scalar Multiplication:", v1 * 3)


# Playlist demonstration
print("\n----- PLAYLIST -----")

playlist = Playlist([
    "Song A",
    "Song B",
    "Song C",
    "Song D"
])

print("Total Songs:", len(playlist))

print("Songs:")
for song in playlist:
    print(song)

print("Song B available:", "Song B" in playlist)
print("Song Z available:", "Song Z" in playlist)