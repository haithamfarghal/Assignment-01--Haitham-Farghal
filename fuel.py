while True:
    try:
        Fraction=input ("Fraction:",)
        x,y=Fraction.split("/")
        x=int(x)
        y=int(y)
        z=(x/y*100)
        if z<=1:
            print("E")
        elif z>=99 :
            print ("F")
        else:


            print (F"{z:.0f}%")
        break

    except (ValueError , ZeroDivisionError) :
        pass

