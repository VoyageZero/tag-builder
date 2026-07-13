import csv
import sys
from pathlib import Path

def parse_tags(fp: str) -> list[list[str]]:
    file = Path(fp)
    if not file.is_file():
        raise ValueError("Object passed is not a file.")
    
    tags = [] 
    with open(file, "r") as f:
        data = csv.reader(f)
        # skip header
        next(data)

        for row in data:
            tags.append(row)

    return tags

def filter_arr(arr: list[list[str]], length: int) -> list[str]:
    if length > len(arr):
        raise ValueError("Length must be less than the length of the tags.")
    tags = []
    for i in range(length):
        tags.append(arr[i][0])

    return tags

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: main.py <length> <file.csv>")

    tags = parse_tags(sys.argv[2])
    filtered_tags = filter_arr(tags, int(sys.argv[1]))

    for t in filtered_tags:
        print(t, end=", ")
