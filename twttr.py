x=input("input:")
output=""

for i in x:
   if i.lower()not in "aeiou":
      output+=i
print("output:",output)


