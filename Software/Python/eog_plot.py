import serial
import time
import matplotlib.pyplot as plt
from collections import deque

PORT = 'COM3'
BAUD = 9600

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)

BUFFER = 200
eog = deque(maxlen=BUFFER)

plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], color='purple')

ax.set_title("EOG Signal")
ax.set_xlabel("Samples")
ax.set_ylabel("Amplitude")
ax.set_xlim(0, BUFFER)
ax.set_ylim(0, 4095)

while True:
    try:
        raw = ser.readline().decode(errors='ignore').strip()
        if not raw:
            continue

        value = int(raw)
        eog.append(value)

        line.set_xdata(range(len(eog)))
        line.set_ydata(eog)
        plt.pause(0.03)   # slower refresh for eye movement

    except:
        continue
