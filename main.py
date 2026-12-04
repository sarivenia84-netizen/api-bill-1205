ENTRY_LINE = "I asked the API one question. It replied in 40 languages, 12 drafts, and a heartfelt apology to my credit card. Cost: more than my rent."

def write_entry():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY_LINE.strip())
    result = ENTRY_LINE.strip()
    print(result)
    print(len(result))

if __name__ == "__main__":
    write_entry()