tokens=["python","is","a","programming","language"]
print("Tokens:",tokens)
print("length of tokens:",len(tokens))
print("first token:",tokens[0])
print("Last token:",tokens[-1])
print("Last token:",tokens[len(tokens)-1])
print("First two tokens:", tokens[0:2])
print("tokens in reverse oeder:",tokens[::-1])
print("Last two tokens:",tokens[-2:])
for token in tokens:
    print(token,end=",")
    