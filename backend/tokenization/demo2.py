text=input("enter a sentence:") or "I love learning python"

print("length=",len(text))
print("Characters in the given text:")

for ch in text:
    print(ch, end=",")