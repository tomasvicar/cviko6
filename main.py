import matplotlib.pyplot as plt

fig, ax = plt.subplots()  # připravení okna pro vykreslení

circle = plt.Circle((0, 0), 2, fill=False, color="blue")  # vytvoření kružnice
ax.add_patch(circle)  # přidání kružnice do okna

circle = plt.Circle((1, 1), 2, fill=False, color="red")  # vytvoření kružnice
ax.add_patch(circle)

circle = plt.Circle((-1, -1), 2, fill=False, color="green")  # vytvoření kružnice
ax.add_patch(circle)


ax.set_xlim(-5, 5) # nastavení rozsahu os, aby bylo vidět celý graf
ax.set_ylim(-5, 5)

ax.set_aspect("equal")  # nastavení stejného poměru os, aby kružnice vypadala jako kruh
plt.show()  # zobrazení okna s kružnicí