import numpy as np
import matplotlib.pyplot as plt
from signal_ICT_StudentName_EnrollmentNo import *

# Generate and plot a unit step & unit impulse (length 20)
n = np.arange(-10, 10)
step = unit_step(n)
impulse = unit_impulse(n)

# Generate a sine wave
t = np.linspace(0, 1, 1000)
sine = sine_wave(2, 5, 0, t)

# Time shifting sine wave
shifted_sine = time_shift(sine, 5)
plt.plot(t, sine, label="Original Sine")
plt.plot(t, shifted_sine, label="Shifted Sine (+5)")
plt.legend()
plt.title("Time Shifting of Sine Wave")
plt.show()

# Addition of unit step & ramp
ramp = ramp_signal(n)
added = signal_addition(step, ramp)
plt.stem(n[:len(added)], added, use_line_collection=True)
plt.title("Unit Step + Ramp Signal")
plt.show()

# Multiplication of sine & cosine wave
cos = cosine_wave(2, 5, 0, t)
multiplied = signal_multiplication(sine, cos)
plt.plot(t[:len(multiplied)], multiplied)
plt.title("Sine × Cosine")
plt.show()