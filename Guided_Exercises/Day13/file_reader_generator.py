
# Create a sample file with 1000 lines

with open("sample_large.txt", "w") as file:
    for number in range(1, 1001):
        file.write(f"This is line {number}\n")


# Generator to read file line by line

def read_file(filename):
    with open(filename, "r") as file:
        for line in file:
            yield line.strip()


print("Reading first 10 lines:")

for count, line in enumerate(read_file("sample_large.txt")):
    if count == 10:
        break

    print(line)
