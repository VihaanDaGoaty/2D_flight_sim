import matplotlib.pyplot as mpl

time_seconds = [0, 1, 2, 3, 4, 5, 6, 7, 8]
altitude_meters = [0, 5, 22, 51, 95, 148, 210, 280, 355]
speed_meters_per_sec = [0, 12, 25, 38, 50, 61, 70, 78, 85]

mpl.plot(time_seconds, altitude_meters, label = "altitude [m]")
mpl.plot(time_seconds, speed_meters_per_sec, label = "speed [m/s]")

mpl.xlabel("Time [sec]")
mpl.ylabel("Value [au]")
mpl.title("Aircraft Altitude [m] vs Time [sec]")
mpl.legend()
mpl.grid(True)

mpl.show()