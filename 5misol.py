sonlar = [3, 1, 3, 2, 1]
korilgan = set()
yangi = []
for son in sonlar:
    if son not in korilgan :
      yangi.append(son)
      korilgan.add(son)

print(yangi)