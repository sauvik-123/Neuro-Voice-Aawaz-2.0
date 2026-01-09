import serial
import time
import matplotlib.pyplot as plt
from collections import deque

# Serial configuration
PORT = 'COM3'
BAUD = 115200

ser = serial.Serial(PORT, BAUD)
time.sleep(2)

# Buffer
BUFFER_SIZE = 300
ecg_data = deque(maxlen=BUFFER_SIZE)

# Plot setup
plt.ion()
fig, ax = plt.subplots()
line, = ax.plot([], [], linewidth=1)

ax.set_title("ECG Signal")
ax.set_xlabel("Samples")
ax.set_ylabel("Amplitude")
ax.set_xlim(0, BUFFER_SIZE)
ax.set_ylim(0, 4095)

while True:
    try:
        value = int(ser.readline().decode().strip())
        ecg_data.append(value)

        line.set_xdata(range(len(ecg_data)))
        line.set_ydata(ecg_data)

        plt.pause(0.01)

    except ValueError:
        pass
