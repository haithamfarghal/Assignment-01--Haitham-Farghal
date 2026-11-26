x=input ("File name:")
x=x.lower()
if x.endswith(".gif"):
    print("image/gif")
elif x.endswith(".jpg"):
    print ("image/jpg")
elif x.endswith(".zip"):
    print("image/zip")
elif x.endswith(".txt"):
    print("image/txt")
elif x.endswith(".pdf"):
    print("application/pdf")
elif x.endswith(".png"):
    print ("image/png")
else:
    print("application/octet-stream")
