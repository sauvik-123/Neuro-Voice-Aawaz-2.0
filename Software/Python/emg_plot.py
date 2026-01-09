import serial
import time
import matplotlib.pyplot as plt
from collections import deque

PORT = 'COM3'
BAUD = 9600

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)

BUFFER = 250
emg = deque(maxlen=BUFFER)

plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], linewidth=2, color='green')

ax.set_title("EMG Signal")
ax.set_xlabel("Samples")
ax.set_ylabel("Amplitude")
ax.set_xlim(0, BUFFER)
ax.set_ylim(0, 4095)

while True:
    try:
        raw = ser.readline().decode(errors='ignore').strip()
        if not raw:
            continue

        value = abs(int(raw))   # EMG spike emphasis
        emg.append(value)

        line.set_xdata(range(len(emg)))
        line.set_ydata(emg)
        plt.pause(0.01)

    except:
        continue
