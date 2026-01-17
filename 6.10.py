import matplotlib.pyplot as plt
temperatures={"Krakow":7,"Warszawa":-2,"Sopot":4,"Koszalin":-1,"Opole":3}

cities = list(temperatures.keys())
values = list(temperatures.values())
plt.bar(cities, values)
plt.title("Temperatures Recorded in Cities")
plt.xlabel("City")
plt.ylabel("Temperature (°C)")
plt.show()