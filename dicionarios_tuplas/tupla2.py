dic1 = {"nome": "ana", "codigo": 1123}
print(dic1)

dic2 = dic1
print(dic2)

dic2["codigo"] = 999
print("dic2: ", dic2)
print("dic1: ", dic1)

copia = dic1.copy()
print(copia)
print(id(dic1))
print(id(dic2))
print(id(copia))

a = copia.get("codigo", -1)
print(a)
print(copia)