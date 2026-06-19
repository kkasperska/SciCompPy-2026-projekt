import matplotlib.pyplot as plt
import numpy as np

#Load data from file
data = np.genfromtxt(
    "sample_ops_decay.tsv",
    delimiter="\t",
    names=True
)

E1 = data["E1"]
E2 = data["E2"]
E3 = data["E3"]

t12 = data["t12"]
t23 = data["t23"]
t31 = data["t31"]

ann_x = data["ann_X"]
ann_y = data["ann_Y"]
ann_z = data["ann_Z"]

#Histograms of photons energy
plt.figure(figsize=(10, 6))

plt.hist(E1, bins=100, histtype="step",
         linewidth=2, label=r"$E_1$")

plt.hist(E2, bins=100, histtype="step",
         linewidth=2, label=r"$E_2$")

plt.hist(E3, bins=100, histtype="step",
         linewidth=2, label=r"$E_3$")

plt.xlabel("Energy [keV]")
plt.ylabel("Counts")
plt.title("Photon energy distributions")
plt.legend(loc="upper left")

plt.tight_layout()
plt.show()

#Dalitz plots - energy
fig, panels = plt.subplots(1, 3, figsize=(14, 4))

h = panels[0].hist2d(E1, E2, bins=100, cmap="jet")
panels[0].set_xlabel(r"$E_1$ [keV]")
panels[0].set_ylabel(r"$E_2$ [keV]")
panels[0].set_title(r"$E_1$ vs $E_2$")
fig.colorbar(h[3], ax=panels[0])

h = panels[1].hist2d(E2, E3, bins=100, cmap="jet")
panels[1].set_xlabel(r"$E_2$ [keV]")
panels[1].set_ylabel(r"$E_3$ [keV]")
panels[1].set_title(r"$E_2$ vs $E_3$")
fig.colorbar(h[3], ax=panels[1])

h = panels[2].hist2d(E3, E1, bins=100, cmap="jet")
panels[2].set_xlabel(r"$E_3$ [keV]")
panels[2].set_ylabel(r"$E_1$ [keV]")
panels[2].set_title(r"$E_3$ vs $E_1$")
fig.colorbar(h[3], ax=panels[2])

plt.tight_layout()
plt.show()

#Dalitz plots - angles
fig, panels = plt.subplots(1, 3, figsize=(14, 4))

h = panels[0].hist2d(t12, t23, bins=100, cmap="jet")
panels[0].set_xlabel(r"$\theta_{12}$ [deg]")
panels[0].set_ylabel(r"$\theta_{23}$ [deg]")
panels[0].set_title(r"$\theta_{12}$ vs $\theta_{23}$")
fig.colorbar(h[3], ax=panels[0])

h = panels[1].hist2d(t23, t31, bins=100, cmap="jet")
panels[1].set_xlabel(r"$\theta_{23}$ [deg]")
panels[1].set_ylabel(r"$\theta_{31}$ [deg]")
panels[1].set_title(r"$\theta_{23}$ vs $\theta_{31}$")
fig.colorbar(h[3], ax=panels[1])

h = panels[2].hist2d(t31, t12, bins=100, cmap="jet")
panels[2].set_xlabel(r"$\theta_{31}$ [deg]")
panels[2].set_ylabel(r"$\theta_{12}$ [deg]")
panels[2].set_title(r"$\theta_{31}$ vs $\theta_{12}$")
fig.colorbar(h[3], ax=panels[2])

plt.tight_layout()
plt.show()

#3D annihilation points
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection="3d")

ax.scatter(
    ann_x,
    ann_y,
    ann_z,
    s=2
)

ax.set_xlabel("ann_X [cm]")
ax.set_ylabel("ann_Y [cm]")
ax.set_zlabel("ann_Z [cm]")

ax.set_title("Annihilation points")

plt.tight_layout()
plt.show()