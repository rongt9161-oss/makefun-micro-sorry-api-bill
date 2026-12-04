"""Entry for the make.fun bounty: Sorry About the API Bill.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = 'Sorry about the API bill — I asked myself one question at 2 a.m. and we argued about it 40,000 times.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
