def read_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            yield line.strip()


for line in read_file("large_file.txt"):
    print(line)