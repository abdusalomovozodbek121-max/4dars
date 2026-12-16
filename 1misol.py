n = int(input("nechta son kiritasiz : "))

s = []

for i in range(n):
    son = int(input(f"{i+1}-sonni kirit"))
    s.append(son)
if len(s) != len(set(s)):
    print("takrorlanuvchi sonlar mavjud")

takror =[]
for x in s:
    if s.count(x) > 1 and x not in takror:
            takror.append(x)

    print("Takrorlangan sonlar:", takror)

else:
    print("Takrorlanuvchi sonlar yo'q.")