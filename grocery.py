Item={



}
while True:
    try:
        x=input(" ")
        x=x.upper()
        if x not in Item:
            Item[x]=1
        else:
            Item[x]+=1
    except EOFError:

        break
for item in sorted(Item):
    print(Item[item],item)
