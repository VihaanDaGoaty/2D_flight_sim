import csv

file_name = "matplotlib demos/demo_data.csv"
time_seconds = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
altitude_meters = [0, 5, 22, 51, 95, 148, 210, 280, 355, 400]
speed_meters_per_sec = [0, 12, 25, 38, 50, 61, 70, 78, 85, 90]

with open(file_name, "w", newline="") as output_file:
    writer = csv.writer(output_file)
    writer.writerow(["time (s)", "alt (m)", "speed (m/s)"])

    for row_index in range(len(time_seconds)):
        writer.writerow([time_seconds[row_index], altitude_meters[row_index], speed_meters_per_sec[row_index]])

print("done - file should be saved now")