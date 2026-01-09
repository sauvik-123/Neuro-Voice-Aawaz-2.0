# Signal Processing Notes — Awaaz 2.0

This document describes how the acquired biosignals are handled and
processed in the Awaaz 2.0 project before visualization.

---

## 1. Signal Acquisition

The biosignals (ECG, EEG, EMG, and EOG) are acquired using appropriate
analog sensors connected to an ESP32/Arduino microcontroller.
Each signal is read as an analog voltage and converted into a digital
value using the onboard ADC.

The sampled data is transmitted to the system through serial
communication at a baud rate of 9600.

---

## 2. Data Transmission

The microcontroller sends the signal data as continuous numeric values
over the serial port.
Each value represents the instantaneous amplitude of the selected
biosignal.

Serial communication is used to ensure real-time data transfer with
minimal latency.

---

## 3. Data Reception in Python

Python receives the incoming serial data using the `pyserial` library.
Initial unstable or incomplete data packets are ignored to ensure
stable visualization.

Only valid numeric values are processed further.

---

## 4. Signal Buffering

A fixed-size buffer is maintained using a queue structure.
This buffer stores the most recent samples and enables smooth
real-time plotting without excessive memory usage.

Older samples are automatically discarded as new data arrives.

---

## 5. Noise Handling

Basic noise handling is implemented by:

- Ignoring empty or corrupted serial data
- Discarding values outside the expected ADC range

Advanced filtering techniques are not applied in the current version
to preserve real-time performance.

---

## 6. Signal Visualization

The processed signal values are visualized using Matplotlib.
Each biosignal is plotted independently to ensure clarity and
avoid signal overlap.

The x-axis represents time (sample index), and the y-axis represents
signal amplitude.

---

## 7. Design Considerations

- Processing is kept lightweight to support real-time operation
- Signal handling is modular to allow independent testing of each signal
- The software design supports future integration of filtering and
  machine learning techniques

---

## 8. Limitations

- The current implementation focuses on visualization only
- No advanced filtering or feature extraction is applied
- The system depends on external hardware and cannot be executed
  directly on GitHub

---

## 9. Future Improvements

Future versions can include:

- Digital filtering for noise reduction
- Feature extraction from biosignals
- Machine learning-based signal classification
- Mapping processed signals to speech or control commands
