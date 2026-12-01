import pandas as pd
import matplotlib.pyplot as plt

flight_data = pd.read_csv("flightsim_Falcon_2026-11-30_17-27_258sec.csv")

#print(flight_data.columns.tolist())
print("Sim Frames (#) = " + str(len(flight_data)))
print("Sim Time (sec) = " + str(flight_data["time_s"].max()))
#print(flight_data)

plt.plot(flight_data["time_s"], flight_data["speed_ms"])
plt.xlabel("Time (sec)")
plt.ylabel("Speed (m/s)")
plt.title("F16 - Speed vs Time")
plt.grid(True)
plt.show()

plt.plot(flight_data["time_s"], flight_data["altitude_m"])
plt.xlabel("Time (sec)")
plt.ylabel("Altitude (m)")
plt.title("F16 - Altitude (m) vs Time(sec) ")
plt.grid(True)
plt.show()