# with open("shortstory.txt.txt", "r", encoding="utf-8") as f:
#     raw_text = f.read()

# print("Total no of characters:", len(raw_text))
# print(raw_text[:99])

import re
with open("shortstory.txt.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
text = raw_text[:50]
result = re.findall(r"\w+|\s|[^\w\s]", text.lower())
print(result)
