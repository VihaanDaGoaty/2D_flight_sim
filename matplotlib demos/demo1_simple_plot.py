import matplotlib.pyplot as mpl

time_seconds = [0, 1, 2, 3, 4, 5, 6, 7, 8]
altitude_meters = [0, 5, 22, 51, 95, 148, 210, 280, 355]

mpl.plot(time_seconds, altitude_meters)
mpl.xlabel("Time [sec]")
mpl.ylabel("Altitude [m]")
mpl.title("Aircraft Altitude [m] vs Time [sec]")
mpl.grid(True)

mpl.show()