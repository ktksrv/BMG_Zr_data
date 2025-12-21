import numpy as np
from scipy import signal, interpolate, stats
import matplotlib.pyplot as plt

no_atoms = 1499
iteration = 1
lower = -1
upper =  1
steps = 9
no_clusters = 3
factors_ns=np.linspace(lower,upper,steps)
plt.figure(figsize=[6,4], dpi=300)
MC_combined = np.zeros([steps*no_clusters,2])
for i in range(no_clusters):
    factors_ns=np.linspace(lower,upper,steps)
    MC_data_new = np.loadtxt('Clusters/{}_cluster/cluster_{}/MC_combined.txt'.format(no_atoms,iteration))
    # tau_o = MC_data[int((steps-1)/2)][1]
    MC_combined[0+steps*i:steps+steps*i,0] = MC_data_new[:,0]
    MC_combined[0+steps*i:steps+steps*i,1] = MC_data_new[:,1]
    # factors_ns = factors_ns[MC_data[:,1]!=0]
    # MC_data = MC_data[MC_data[:,1]!=0]
    # plt.scatter(factors_ns,MC_data[:,1]/tau_o)
    plt.scatter(MC_data_new[:,0],MC_data_new[:,1])
    iteration= iteration+1
MC_combined = MC_combined[MC_combined[:,1]!=0]
slope, intercept, r, _, _ = stats.linregress(MC_combined[:,0],MC_combined[:,1])
x=np.linspace(lower,upper,2)
y=slope*x+intercept
plt.plot(x,y,'r')
plt.text(lower,1.00,'y={}x+{}'.format(round(slope,5),round(intercept,5)))
plt.text(lower,0.95,'R\u00b2={}'.format(r**2))
plt.xlabel("Normalised normal stress")
plt.ylabel("Normalised shear stress")
plt.title("Cumulative MC coefficient for {} atoms".format(no_atoms))
plt.savefig('Clusters/{}_cluster/avg_MC_{}.png'.format(no_atoms,no_atoms))