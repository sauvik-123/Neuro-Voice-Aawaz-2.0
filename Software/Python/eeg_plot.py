import serial
import time
import matplotlib.pyplot as plt
from collections import deque

PORT = 'COM3'
BAUD = 9600

ser = serial.Serial(PORT, BAUD, timeout=1)
time.sleep(2)

BUFFER = 300
eeg = deque(maxlen=BUFFER)

plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], color='blue')

ax.set_title("EEG Signal")
ax.set_xlabel("Samples")
ax.set_ylabel("Amplitude")
ax.set_xlim(0, BUFFER)

while True:
    try:
        raw = ser.readline().decode(errors='ignore').strip()
        if not raw:
            continue

        value = int(raw)
        eeg.append(value)

        ax.set_ylim(min(eeg)-50, max(eeg)+50)

        line.set_xdata(range(len(eeg)))
        line.set_ydata(eeg)
        plt.pause(0.01)

    except:
        continue
