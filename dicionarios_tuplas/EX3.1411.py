def acimamedia(lista):
    for i in lista:
        if(i["media"] > 6):
            print(i)

lista = [
    {"cod": 12, "media": 5},
    {"cod": 13, "media": 7},
    {"cod": 14, "media": 8},
    {"cod": 15, "media": 2},
    {"cod": 16, "media": 1}
]

acimamedia(lista)


