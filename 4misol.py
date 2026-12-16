gap = input(" matinni kiriting :").lower()
unlilar = {"a","e","i","o","u"}
bor = set(gap).intersection(unlilar)
yoq = unlilar - bor
print("ishlatilganlari : ",bor)
print("har hil unlilar soni :", len(bor))
print("ishlatilmagan unlilar : ",yoq)