import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

flight_data = pd.read_csv("flightsim_Falcon_2026-11-30_17-27_258sec.csv")

aircraft_name = "F16"
stall_angle_deg = 25.0
published_lift_to_drag = 15.34

#print(flight_data.columns.tolist())
print("Sim Frames (#) = " + str(len(flight_data)))
print("Sim Time (sec) = " + str(flight_data["time_s"].max()))
#print(flight_data)

lift_magnitude_newtons = np.hypot(flight_data["lift_x_N"], flight_data["lift_y_N"])
drag_magnitude_newtons = np.hypot(flight_data["drag_x_N"], flight_data["drag_y_N"])
weight_newtons = flight_data["mass_kg"] * 9.81
lift_to_drag_ratio = lift_magnitude_newtons / drag_magnitude_newtons.replace(0, np.nan)

plt.plot(flight_data["time_s"], flight_data["speed_ms"])
plt.xlabel("Time (sec)")
plt.ylabel("Speed (m/s)")
plt.title(aircraft_name + " - Speed vs Time")
plt.grid(True)
plt.show()

plt.plot(flight_data["time_s"], flight_data["altitude_m"])
plt.xlabel("Time (sec)")
plt.ylabel("Altitude (m)")
plt.title(aircraft_name + " - Altitude vs Time")
plt.grid(True)
plt.show()

plt.plot(flight_data["time_s"], lift_magnitude_newtons / 1000, label="Lift")
plt.plot(flight_data["time_s"], drag_magnitude_newtons / 1000, label="Drag")
plt.plot(flight_data["time_s"], flight_data["thrust_N"] / 1000, label="Thrust")
plt.plot(flight_data["time_s"], weight_newtons / 1000, label="Weight")
plt.xlabel("Time (sec)")
plt.ylabel("Force (kN)")
plt.title(aircraft_name + " - Four Forces vs Time")
plt.legend()
plt.grid(True)
plt.show()

plt.plot(flight_data["x_disp_m"] / 1000, flight_data["altitude_m"] / 1000)
plt.xlabel("Distance Travelled (km)")
plt.ylabel("Altitude (km)")
plt.title(aircraft_name + " - Flight Path")
plt.grid(True)
plt.show()

plt.plot(flight_data["speed_ms"], flight_data["drag_parasite_N"] / 1000, label="Parasitic")
plt.plot(flight_data["speed_ms"], flight_data["drag_induced_N"] / 1000, label="Induced")
plt.xlabel("Airspeed (m/s)")
plt.ylabel("Drag (kN)")
plt.title(aircraft_name + " - Drag Components vs Airspeed")
plt.legend()
plt.grid(True)
plt.show()

plt.plot(flight_data["time_s"], lift_to_drag_ratio, label="Simulated")
plt.axhline(published_lift_to_drag, color="red", linestyle="--", label="Published")
plt.xlabel("Time (sec)")
plt.ylabel("Lift to Drag Ratio")
plt.title(aircraft_name + " - Lift to Drag vs Time")
plt.ylim(0, 25)
plt.legend()
plt.grid(True)
plt.show()

plt.plot(flight_data["aoa_deg"], flight_data["c_l"], ".", markersize=2)
plt.axvline(stall_angle_deg, color="red", linestyle="--", label="Stall Angle")
plt.xlabel("Angle of Attack (deg)")
plt.ylabel("Lift Coefficient")
plt.title(aircraft_name + " - Lift Coefficient vs Angle of Attack")
plt.legend()
plt.grid(True)
plt.show()

plt.plot(flight_data["time_s"], flight_data["mach"])
plt.xlabel("Time (sec)")
plt.ylabel("Mach Number")
plt.title(aircraft_name + " - Mach Number vs Time")
plt.grid(True)
plt.show()