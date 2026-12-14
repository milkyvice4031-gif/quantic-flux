
expression=input("Expression: ")

x, y, z = expression.split(" ")
x = float(x)
z = float(z)


if y=="/":
   d= x/z
   print(f"{d:.1f}")

elif y=="+":
     d = x + z
     print(f"{d:.1f}")

elif y =="-":
     d = x - z
     print(f"{d:.1f}")

elif y=="*":
     d = x * z
     print(f"{d:.1f}")
else:
     print("error")

