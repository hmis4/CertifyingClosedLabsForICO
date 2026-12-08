import numpy as np
import matplotlib
import matplotlib.pyplot as plt

def VBC(eta,R):
    CHSH_right = (2+np.sqrt(2))/4 * (1-R)**4
    CHSH_wrong = 3/4 * (1-eta)*R*(1 + (1-R) + (1-R)**2 + (1-R)**3)
    DCO_right = (1-R)**4 + (1-eta)*R*(1-R)**3
    DCO_wrong = 1/2 * (1-eta)*R*(1+ (1-R) + (1-R)**2)
    numer = CHSH_wrong + CHSH_right + DCO_right + DCO_wrong
    tot_prob = (1-eta)*R*(1 + (1-R) + (1-R)**2 + (1-R)**3) + (1-R)**4
    return numer/tot_prob

def threseff(R):
    numer = (np.sqrt(2)-1)*(1-R)**4
    denom = 2*R*(1 + (1-R) + (1-R)**2)
    eff = 1 - numer/denom
    if (eff > 0):
        return eff
    else:
        return 0


R_vec = np.linspace(0,1,6)
eta_vec = np.linspace(0,1,1001)

fsize=22 # fontsize for the figures
matplotlib.rcParams.update({'font.size': fsize})
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Arial"]


#colors = ['#663052', '#7f3c67', '#9b497d', '#b25d93', '#c584ae', '#d4a4c2', '#e7cdde']
#colors = ['#663052', '#804F6E', '#9A6F8A', '#B38EA6', '#CDAEC2', '#E7CDDE']
#colors = ['#562B69', '#814184', '#AB5B9A', '#CE7BB0', '#EAA0C6', '#FFCCE2']
colors = ['#301E4E', '#76377A', '#A75997', '#CB7DAF', '#EAA4C8', '#FFD0E4']


xvec = [0.05, 0.05, 0.95]

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111)
bbox = ax.get_position()
new_bbox = (bbox.x0 + xvec[0], bbox.y0 + xvec[1], bbox.width * xvec[2], bbox.height * xvec[2])
ax.set_position(new_bbox)
for i in range(len(R_vec)):
    ax.plot(eta_vec, VBC(eta_vec,R_vec[i]), linewidth=3, color=colors[i], label=f'R={round(R_vec[i],1)}')
# ax.plot(sr24['loss'], sr24['keyrate'], linestyle=linesty[0], color=colors[0], linewidth=2, label='This work, ideal')
ax.axhline(y=1.75, linewidth=3, linestyle='--', color='k', label='DCO bound')
ax.set_xlabel('Detector efficiency, $\eta$')
ax.set_ylabel('VBC inequality value')
#ax.legend(loc='lower left', fontsize=20, handlelength=1, labelspacing=0.3)
ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0.0, fontsize=18, labelspacing=0.3)
ax.set_aspect(1.25)
ax.set_xlim([0, 1])
plt.show()

R_vec = np.linspace(0.0000001,1,10000)
eta_vec = np.zeros_like(R_vec)
for i in range(len(R_vec)):
    eta_vec[i] = threseff(R_vec[i])

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111)
bbox = ax.get_position()
new_bbox = (bbox.x0 + xvec[0], bbox.y0 + xvec[1], bbox.width * xvec[2], bbox.height * xvec[2])
ax.set_position(new_bbox)
ax.plot(R_vec, eta_vec, linewidth=3, color=colors[1])
# ax.plot(sr24['loss'], sr24['keyrate'], linestyle=linesty[0], color=colors[0], linewidth=2, label='This work, ideal')
ax.set_xlabel('Reflectivity, $R$')
ax.set_ylabel('Threshold detector efficiency, $\eta$')
#ax.legend(loc='lower left', fontsize=20, handlelength=1, labelspacing=0.3)
#ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0.0, fontsize=18, labelspacing=0.3)
ax.set_aspect(1)
ax.set_xlim([0, 1])
ax.set_ylim([-0.05, 1.05])
plt.show()