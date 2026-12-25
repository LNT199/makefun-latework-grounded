"""Print the late-to-work excuse and save it to /output/entry.txt when possible."""

entry = "I'm thirty-four, but Mum rang at 8:40, decided I sounded tired, grounded me, and called my boss to make it official."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry + "\n")
except OSError:
    pass
