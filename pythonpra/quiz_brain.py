with open("data.txt", "w") as king:
    content = king.write("Hi This is manish")
    als = content.read()
    print(als)
