def avg_speed(d,t,t2):
    return d/(t*60+t2)*60
distance=int(input('Enter distance in km: '))
time=int(input('Enter number of travel hours: '))
time2=int(input('Enter number of travel minutes: '))
print(f'Average speed: {avg_speed(distance,time,time2)} km/h ')