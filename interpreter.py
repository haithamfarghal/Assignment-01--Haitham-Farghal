expression = input("Expression: ").strip()
x, y, z = expression.split(" ")

x = int(x)
z = int(z)

if y == "+":
    print(F"{x + z:.1f}")
elif y == "-":
     print(F" {x - z:.1f}")
elif y == "*":
     print (F"{x * z:.1f}")
elif y == "/":
     print (F"{x / z:.1f}")

