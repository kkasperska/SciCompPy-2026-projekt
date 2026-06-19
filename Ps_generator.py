import numpy as np
from scipy.spatial.transform import Rotation

Mps = 1022.0 #keV - positronium mass
me = 511.0 #keV - electron mass

ME_max = 7.7e-6 #max value of the oPs matrix element

R_sphere = 1.0 #cm - radius of the sphere for random annihilation point

rng = np.random.default_rng()

def matrix_element(E1, E2, E3):
    M =(
        ((me - E1) / (E2 * E3)) ** 2
        + ((me - E2) / (E1 * E3)) ** 2
        + ((me - E3) / (E1 * E2)) ** 2
    )
    return M

#Calculating the angles between the photons momentum vectors:
def calculate_angles(p1, p2, p3):
    if p3 <= 0:
        t12 = -1
        t23 = -1
        t31 = -1
        return t12, t23, t31
    
    a12 = (p3*p3-p1*p1-p2*p2)/(2*p1*p2)
    a23 = (p1*p1-p2*p2-p3*p3)/(2*p2*p3)

    if -1 <= a12 <= 1 and -1 <= a23 <= 1:
        t12 = np.arccos(a12)
        t23 = np.arccos(a23)
        t31 = 2 * np.pi - t12 - t23
        return t12, t23, t31
    else:
        t12 = -1
        t23 = -1
        t31 = -1
        return t12, t23, t31

#Writing events into file:
def write_event(f,
                E1, E2, E3,
                p1_vec, p2_vec, p3_vec,
                t12, t23, t31,
                ann):

    row = [
        E1, E2, E3,
        p1_vec[0], p1_vec[1], p1_vec[2],
        p2_vec[0], p2_vec[1], p2_vec[2],
        p3_vec[0], p3_vec[1], p3_vec[2],
        t12, t23, t31,
        ann[0], ann[1], ann[2]
    ]

    f.write("\t".join(map(str, row)) + "\n")

#Random unit vector:
def rnd_unit_vector():
    phi = rng.uniform(0, 2 * np.pi)
    costheta = rng.uniform(-1, 1)
    sintheta = np.sqrt(1 - costheta ** 2)
    return np.array([sintheta * np.cos(phi),
                    sintheta * np.sin(phi),
                    costheta])

#Random annihilation point in a sphere of radius R:
def random_point(R):
    phi = rng.uniform(0, 2 * np.pi)
    costheta = rng.uniform(-1, 1)
    sintheta = np.sqrt(1 - costheta ** 2)
    r = R * np.cbrt(rng.random())
    return np.array([r * sintheta * np.cos(phi),
                    r * sintheta * np.sin(phi),
                    r * costheta])

#Generation of the o-Ps decay into three photons:
def generate_oPs_decay(f):

    while True:

        #Sampling the energies of the three photons:
        u = rng.random()
        v = rng.random()

        if u + v > 1:
            u = 1 - u
            v = 1 - v
        E1 = u * Mps
        E2 = v * Mps
        E3 = Mps - E1 - E2

        #Angles between the photons momenta (massless photons, pi = Ei):
        angles = calculate_angles(E1, E2, E3)
        t12, t23, t31 = angles

        if t12 == -1 and t23 == -1 and t31 == -1:
            continue

        #Monte Carlo Hit-or-Miss
        #based on the matrix element (propotional to probability):
        weight = matrix_element(E1, E2, E3)

        if rng.uniform(0.0, ME_max) > weight:
            continue

        #Constructing momentum vectors:
        p1_vec = np.array([E1, 0, 0])
        p2_vec = np.array([E2 * np.cos(t12), E2 * np.sin(t12), 0])
        p3_vec = np.array([E3 * np.cos(t12+t23), E3 * np.sin(t12+t23), 0])

        #Random rotation in the 3D space:
        R = Rotation.random(random_state=rng)
        p1_vec, p2_vec, p3_vec = R.apply([p1_vec, p2_vec, p3_vec])

        #Random annihilation point, R_sphere = 1.0 cm:
        ann = random_point(R_sphere)

        #Writing into a file:
        write_event(f,
                    E1, E2, E3,
                    p1_vec, p2_vec, p3_vec,
                    np.degrees(t12), np.degrees(t23),
                    np.degrees(t31), ann)
        break

def generate_pPs_decay(f):

    u1 = rnd_unit_vector()

    p1_vec = u1 * me
    p2_vec = -p1_vec

    #Random annihilation point, R_sphere = 1.0 cm:
    ann = random_point(R_sphere)

    #Writing into a file:
    write_event(f,
                511, 511, 0,
                p1_vec, p2_vec, np.zeros(3),
                180.0, 0.0, 0.0,
                ann)