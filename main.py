from pyscript import display, document
import numpy as np
import matplotlib.pyplot as plt

def sample_numpy(e):
    document.getElementById('output').innerHTML = ""

    days = np.array(['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'])
    hours = np.array([2, 3, 1, 2, 4, 6, 5])

    plt.figure()
    plt.plot(days, hours, marker='o')

    plt.title("Hours Spent Gaming This Week")
    plt.xlabel("Day")
    plt.ylabel("Hours")

    display(plt, target="output")