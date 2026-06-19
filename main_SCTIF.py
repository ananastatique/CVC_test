from simul_SCTIF import *
import Code_SCTIF.metals_SCTIF as met

# sim_charge = Simulation()
# # sim_charge.sweep_B()
# sim_charge.sweep_T()

sim_spin = Simulation()
sim_spin.tau_coeff[-2] = 1
sim_spin.sweep_B()
sim_spin.sweep_T(BT = np.array([1,2,3,5,10,15]))#, phi_max =5) [1,2,3,5,10,15]
# sig = sim_spin.compute_RH()
# print(sig)
