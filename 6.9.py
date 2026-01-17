data={"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}
print(list(dict(filter(lambda item: item[1] > 0, data.items())).keys()))

