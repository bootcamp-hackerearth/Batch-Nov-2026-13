
# Task 1: Money Class

class Money:
    def __init__(self, amount):
        self.amount = amount

    def __repr__(self):
        return f"Money({self.amount})"

    def __str__(self):
        return f"Rs. {self.amount}"


money1 = Money(500)

print("TASK 1: MONEY")
print(repr(money1))
print(str(money1))


# Task 2: Comparison and Sorting

class MoneyComparison:
    def __init__(self, amount):
        self.amount = amount

    def __eq__(self, other):
        return self.amount == other.amount

    def __lt__(self, other):
        return self.amount < other.amount

    def __repr__(self):
        return str(self.amount)


print("\nTASK 2: COMPARISON")

m1 = MoneyComparison(500)
m2 = MoneyComparison(300)
m3 = MoneyComparison(700)

print("Equal:", m1 == m2)

money_list = [m1, m2, m3]
money_list.sort()

print("Sorted:", money_list)


# Task 3: Vector Class

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        return Vector(self.x * number, self.y * number)

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


print("\nTASK 3: VECTOR")

v1 = Vector(10, 20)
v2 = Vector(5, 5)

print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Multiplication:", v1 * 3)


# Task 4: Playlist Class

class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)

    def __iter__(self):
        return iter(self.songs)

    def __contains__(self, song):
        return song in self.songs


print("\nTASK 4: PLAYLIST")

my_playlist = Playlist(["Song A", "Song B", "Song C"])

print("Number of songs:", len(my_playlist))

print("Songs:")
for song in my_playlist:
    print(song)

print("Song B available:", "Song B" in my_playlist)
print("Song D available:", "Song D" in my_playlist)
