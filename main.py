

from matplotlib import pyplot as plt

signal = [float(line) for line in open("ekg_signal.txt", "r")]
# with open("ekg_signal.txt", "r") as file:
#     signal = [float(line) for line in file]
    # signal = []
    # for line in file:
    #     signal.append(float(line))

print(signal)


plt.plot( signal)
plt.show()













