filformat = input("File name:").lower().strip()

if filformat.endswith(".gif"):
    print("image/gif")

elif filformat.endswith(".jpg"):
    print("image/jpeg")

elif filformat.endswith(".jpeg"):
    print("image/jpeg")


elif filformat.endswith(".png"):
    print("image/png")


elif filformat.endswith(".pdf"):
    print("application/pdf")


elif filformat.endswith(".txt"):
    print("text/plain")


elif filformat.endswith(".zip"):
    print("application/zip")

else:
    print("application/octet-stream")




