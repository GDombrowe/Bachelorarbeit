import csv
import msvcrt
import serial
import time

PORT = "COM3"
BAUDRATE = 115200

participant = input("Probandkürzel (z.B. gd): ").strip()
type_of_movement = input("Bewegungsart (z.B. trinken): ").strip()
take = input("Durchgang (z.B. 1): ").strip()
filename = f"{participant}_{type_of_movement}_{take}.csv"

start_time = time.monotonic()
time_to_begin_movement = start_time + 5
time_to_end_movement = start_time + 15
time_to_end_recording = start_time + 20

movement_start_printed = False
movement_end_printed = False
recording_end_printed = False

# https://pyserial.readthedocs.io/en/latest/pyserial_api.html
ser = serial.Serial(PORT, BAUDRATE, timeout=0.1)

print("Geht los")

with open(filename, "w", newline="") as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow([
        "time",
        "ax",
        "ay",
        "az",
        "gx",
        "gy",
        "gz"
    ])

    while True:
        current_time = time.monotonic()
        
        if current_time >= time_to_begin_movement and not movement_start_printed:
            print("Bewegung ausführen!")
            movement_start_printed = True
        if current_time >= time_to_end_movement and not movement_end_printed:
            print("Bewegung beenden und Hand ausruhen!")
            movement_end_printed = True
        if current_time >= time_to_end_recording and not recording_end_printed:
            print("Aufzeichnung wird beendet!")
            recording_end_printed = True
            break

        if msvcrt.kbhit():
            key = msvcrt.getch()
            if key in (b"q", b"Q"):
                break

        # https://pyserial.readthedocs.io/en/latest/shortintro.html
        line = ser.readline().decode("utf-8", errors="ignore").strip()
        values = line.split(",")
        csv_writer.writerow(values)

ser.close()