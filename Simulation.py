from Ps_generator import generate_pPs_decay, generate_oPs_decay

N_pPs = 10000 #number of pPs (2 gamma) decays
N_oPs = 10000 #number of oPs (3 gamma) decays

header = (
    "E1\tE2\tE3\t"
    "p1_X\tp1_Y\tp1_Z\t"
    "p2_X\tp2_Y\tp2_Z\t"
    "p3_X\tp3_Y\tp3_Z\t"
    "t12\tt23\tt31\t"
    "ann_X\tann_Y\tann_Z\n"
)

with open("pps_decay.tsv", "w") as f_pps:
    f_pps.write(header)
    for i in range(N_pPs):
        generate_pPs_decay(f_pps)

with open("ops_decay.tsv", "w") as f_ops:
    f_ops.write(header)
    for i in range(N_oPs):
        generate_oPs_decay(f_ops)