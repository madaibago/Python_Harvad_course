'''This code plots a 2D map of the phase potential vs Omega and delta'''

import matplotlib.pyplot as plt
import numpy as np
from math import *
import os, sys, re, time
from scipy.signal import find_peaks
from scipy.stats.distributions import t

start_time = time.time()

# sizes of fig titles, axes labels, ticks, legends and markers
ttl, lbs, tks, lgd, mkrs = 15, 19, 17, 15, 6
# sizes of fig in x and y direction, line width of curve
xsize, ysize, lnw = 7, 6, 2
plt.rc('mathtext', fontset='cm')
plt.rc('xtick',labelsize=tks), plt.rc('ytick',labelsize=tks)
plt.rc('xtick', direction='in'), plt.rc('ytick',direction='in')
plt.rc('legend', fontsize=lgd)
plt.rc('axes', labelsize=lbs)
plt.rc('axes', titlepad=5), plt.rc('axes', titlesize=ttl)
# plt.rc('lines', markersize=mkrs)
plt.rc('lines', linewidth=lnw)
plt.rc('figure', figsize=(xsize,ysize))
# This make the figure to fit completely in the displayed window
plt.rc('figure', autolayout=True)

def grids(ax, n):
    lw, alp_maj, alp_min = 0.2, 0.3, 0.1
    if n>1:
        for i in range(n):
            ax[i].grid(visible=True, which='major', color='#999999', linestyle='-', lw=lw, alpha=alp_maj)
            # ax[i].minorticks_on()
            # ax[i].grid(visible=True, which='minor', color='#999999', linestyle='-', alpha=alp_min)
    else:
        ax.grid(visible=True, which='major', color='#999999', linestyle='-', lw=lw, alpha=alp_maj)
        # ax.minorticks_on()
        # ax.grid(visible=True, which='minor', color='#999999', linestyle='-', alpha=alp_min)
def plots(ax, n, xlab, ylab, x, y, mkr='', lab='', stem=0, alp=1):
    loc = 'best'
    if n == 1:
        # ax.tick_params(labelsize=tks)
        ax.set_xlabel(xlab)#, fontsize=lbs)
        ax.set_ylabel(ylab)#, fontsize=lbs)
        if not (stem):
            ax.plot(x, y, mkr, label=lab, alpha=alp)
        else:
            markerline, stemlines, baseline = ax.stem(x, y, markerfmt='o', label=lab)
            plt.setp(stemlines, 'color', plt.getp(markerline, 'color'))
            # print(plt.getp(markerline, 'color'))
            plt.setp(stemlines, 'linestyle', 'dotted')
        ax.legend(loc=loc,framealpha=0)
    else:
        for i in range(n):
            # ax[i].tick_params(labelsize=tks)
            ax[i].set_ylabel(ylab[i]) #, fontsize=lbs)
            if not(stem):
                ax[i].plot(x, y[i,:], mkr, label=lab, alpha=alp)
            else:
                markerline, stemlines, baseline = ax[i].stem(x, y[i,:], markerfmt='o', label=lab)
                plt.setp(stemlines, 'color', plt.getp(markerline, 'color'))
                plt.setp(stemlines, 'linestyle', 'dotted')

            if i == (n-1):
                # print(lab)
                ax[i].set_xlabel(xlab) # fontsize=lbs)
                # ax[i].tick_params(labelsize=tks)
                if lab != '':
                    ax[i].legend(loc=loc,framealpha=0)
                ax[0].legend(loc=loc)
    plt.tight_layout()
    grids(ax,n)
def mapping(fig, ax, mat, extent, cbar_ax, xlab, ylab, cbar_lab, ticks=0, min=None, max=None, note=None, cmap=None):
    im = ax.imshow(mat, origin='lower', extent=extent, aspect='auto',vmin=min, vmax=max, cmap=cmap)
                #    norm=colors.Normalize(vmin=min, vmax=max))
    cbar = fig.colorbar(ax=ax, cax=cbar_ax, mappable=im, orientation='vertical')
    cbar.set_label(cbar_lab)
    # Align the tick labels of the color bar to the right
    cbar.ax.yaxis.set_tick_params(pad=39)
    for tick in cbar.ax.get_yticklabels():
        tick.set_ha('right')
    if ticks:
        cbar.set_ticks([im.norm.vmin, im.norm.vmax])
        cbar.set_ticklabels(['lowest', 'largest'])
    ax.set_ylabel(ylab), ax.set_xlabel(xlab)
    ax.annotate(note,xy=(-0.15, -0.17), xycoords='axes fraction', fontsize=8, ha='left', va='bottom')
    # fig.text(0.0, 0.0, note, wrap=True, ha='left', fontsize=8)
    grids(ax,1)
def gen_t_array(ti,dt_simu,n_simu,m_size):
    t_step = dt_simu*n_simu
    t_arr = np.ones(m_size-1)*t_step*1e12
    t = np.cumsum(np.hstack((ti*1e12,t_arr)))
    return t

path        = r'C:\Users\madai\OneDrive\Documentos\PhD\Thesis_manuscript\Transfer' # '/home/mi263157/py_codes'   # Path to data files
savefigPath = r'C:\Users\madai\OneDrive\Documentos\PhD\Thesis_manuscript\Transfer' # '/home/mi263157/py_codes'   # Path to save figures
savetxtPath = r'C:\Users\madai\OneDrive\Documentos\PhD\Thesis_manuscript\Transfer' # '/home/mi263157/py_codes'   # Path to save txt files
os.chdir(path)

###################################################################################################################
# I will calculate V_psi for different detunings and psi1 along all psi
# I will do this with the equation: V_psi  = det*psi - eps*np.cos(psi-psi1) - eps2f*np.cos(2*psi)
# As a result I will have V_psi as a 3D array with shape (det_array.size, psi_array.size, psi.size)
# For each detunnin and psi1 I will calculate the depth of the potential well at pi and 2pi

# 2D map # 1: as a function of detunning and delta_psi

DOmega = 253*1e-3  # MHz # Omega = 15*1e-3
f0 = 4.737*1 # MHz
frf = np.linspace(2*f0-0.85*DOmega,2*f0+0.85*DOmega, 201)
Omega = np.linspace(-18,18,201)*1e-3
psi1, det, psi = 0, -2*f0+frf, np.linspace(0,6*pi,601) # psi1 = np.linspace(0,2*pi,201)
Omega_array = Omega[np.newaxis,:,np.newaxis] # psi1_array = psi1[np.newaxis,:,np.newaxis]
det_array = det[:,np.newaxis,np.newaxis]
psi_array = psi[np.newaxis,np.newaxis,:]
eps1f, eps2f = -Omega_array, -DOmega/2
eps3f = 0*eps1f/4
psi0 = 0*pi
beta1f, beta3f, psi2 = 1/2*pi, 0*pi, 1/2*(np.arcsin(det_array/DOmega)+psi0)
# sum if normal beta sweeping, minus if it is a phase delay
betap = beta1f 

det_psi, cos_psi   = - det_array/2*psi_array, - eps1f*np.cos(psi_array - psi2 - betap)
cos_2psi, cos_3psi = - eps2f/2*np.cos(2*psi_array-psi0), - eps3f/3*np.cos(3*(psi_array + psi1) - psi2 - beta3f)

V_psi  = -(det_psi + cos_psi + cos_2psi + cos_3psi)
print(f'V_psi.shape: {V_psi.shape}')

# I will calculate the depth of the potential well at pi and 2pi
pot_0, pot_pi = np.zeros((det_array.size,Omega_array.size)), np.zeros((det_array.size,Omega_array.size))
for i in range(det_array.size):
    for j in range(Omega_array.size):
        V_psi_i_j = V_psi[i,j,:]
        if psi0 == 0:
            peaks, _   = find_peaks( V_psi_i_j[psi>pi/4])
            valleys, _ = find_peaks(-V_psi_i_j[psi>pi/4])
            # Compare peaks around valley[0] and choose the smaller one
            peaks_pi = V_psi_i_j[psi>pi/4][peaks[:2]]
            pot_pi[i,j] = min(peaks_pi - V_psi_i_j[psi>pi/4][valleys[0]]) 
            # Compare peaks around valley[1] and choose the smaller one
            peaks_0 = V_psi_i_j[psi>pi/4][peaks[1:3]]
            pot_0[i,j]  = min(peaks_0 - V_psi_i_j[psi>pi/4][valleys[1]])
        else:
            # try:
            peaks, _   = find_peaks( V_psi_i_j[psi>pi/4])
            valleys, _ = find_peaks(-V_psi_i_j[psi>pi/4])
            # if the position of the first valley is greater than pi, then set pot_0[i,j], pot_pi[i,j]. Compensate for the fact that psi starts at 0
            if psi[psi>pi/4][valleys[0]] > pi:
                print(valleys[0], psi[valleys[0]])
                pot_0[i,j], pot_pi[i,j] = np.nan, np.nan 
            else:
                # Compare peaks around valley[0] and choose the smaller one
                peaks_pi = V_psi_i_j[psi>pi/4][peaks[:2]]
                pot_pi[i,j] = min(peaks_pi - V_psi_i_j[psi>pi/4][valleys[1]])
                # Compare peaks around valley[1] and choose the smaller one
                peaks_0 = V_psi_i_j[psi>pi/4][peaks[1:3]]
                pot_0[i,j]  = min(peaks_0 - V_psi_i_j[psi>pi/4][valleys[2]])
                # if (abs(pot_0[i,j]) < 1e-6) or (abs(pot_pi[i,j]) < 1e-6):
                #     pot_0[i,j], pot_pi[i,j] = np.nan, np.nan
            # except IndexError: # Exception as e:
            #     pot_0[i,j], pot_pi[i,j] = np.nan, np.nan
            #     print(pot_0[i,j] - pot_pi[i,j])
            #     continue


# I want to do the operation pot_0 - pot_pi, but setting nan when any of the values is nan
# I will use np.where to do this
noMasked_mat = pot_0 - pot_pi
mat = np.ma.masked_invalid(noMasked_mat)
cmap = plt.cm.RdBu.copy()  # Always use a copy to avoid modifying the global colormap
cmap.set_bad(color='white', alpha=0)  # Set NaNs to be white or fully transparent

# Invert the first axis of mat. This is because frf and det are in opposite order
# mat = np.flip(mat, axis=0)
fig = plt.figure()
ax = fig.add_subplot(111)
bar_pos = [0.907, 0.14, 0.04, 0.83] # [0.915, 0.11, 0.04, 0.855] # if vertical and not using "set_aspect()" method: [0.96, 0.105, 0.04, 0.855] # [0.11, -0.03, 0.84, 0.04]
cbar_ax = fig.add_axes(bar_pos)
extent = [Omega[0]*1e3, Omega[-1]*1e3,det[0]/DOmega,det[-1]/DOmega] # frf[0],frf[-1]] # 
xlab, ylab = "$\Omega$", '$\delta/\Delta\Omega$' # '$\Delta\psi/\pi$', 'detuning'
cbar_lab   = '$\Delta W$' # '$V(\psi_0)-V(\psi_{\pi})$' # 'well depth'
mapping(fig, ax, mat, extent, cbar_ax, xlab, ylab, cbar_lab,cmap=cmap)# 'RdBu')
ax.tick_params(axis='x', which='major', pad=8)
ax.set_aspect(1.0/ax.get_data_ratio(), adjustable='box')
# Set the y ticks in 0,0.2,0.4...1.0 and the same for negative numbers
ax.set_yticks(np.linspace(-0.8,0.8,9)) #, ax.set_xticks(np.linspace(0,2,9))
ax.set_xticks(np.linspace(-15,15,7))
fig.tight_layout()
fig_end = '_vpaper'
figname = 'DW_2Dmap_vs_det_Omega' + fig_end
fig.savefig(f'{savefigPath}/{figname}.png', bbox_inches='tight', dpi=300)
fig.savefig(f'{savefigPath}/{figname}.pdf', bbox_inches='tight')

# Plot pot_0 - pot_pi for a constant detunning
# fig3, ax3 = plt.subplots(1,1)
# xlab, ylab = 'Coupling strength $\Omega$','$\Delta W$'
# det_1 = DOmega*(0.4)
# i1 = np.argmin(np.abs(det-det_1))  # np.argmin(np.abs(eps3f/eps-0.0)) 
# leg = f'{det[i1]/DOmega:4.1f}'
# x, y = Omega*1e3, pot_0[i1,:]-pot_pi[i1,:]
# plots(ax3,1,xlab,ylab,x,y,'k')#,lab=leg)
# det_2 = DOmega*(-0.0)
# i1 = np.argmin(np.abs(det-det_2))  # np.argmin(np.abs(eps3f/eps-0.0)) 
# leg = f'{det[i1]/DOmega:4.1f}'
# x, y = psi1/pi, pot_0[i1,:]-pot_pi[i1,:]
# plots(ax3,1,xlab,ylab,x,y,'r',lab=leg)
# det_3 = DOmega*(0.6)
# i1 = np.argmin(np.abs(det-det_3))  # np.argmin(np.abs(eps3f/eps-0.0)) 
# leg = f'{det[i1]/DOmega:4.1f}'
# x, y = psi1/pi, pot_0[i1,:]-pot_pi[i1,:]
# plots(ax3,1,xlab,ylab,x,y,'k',lab=leg)
# ax3.set_ylim(-0.044,0.044)
# ax3.legend(loc='upper left',framealpha=0.0) #,title="$\delta/\Delta\Omega$")
# figname = 'DW_vs_Omega' + fig_end
# fig3.savefig(f'{savefigPath}/{figname}.png', bbox_inches='tight', dpi=300)
# fig3.savefig(f'{savefigPath}/{figname}.pdf', bbox_inches='tight')

# Plot pot_0 - pot_pi for a constant beta
# fig3, ax3 = plt.subplots(1,1)
# mk_colors = ['#1f77b4','#ff7f0e','#2ca02c','#d62728','#9467bd','#8c564b','#e377c2','#7f7f7f','#bcbd22','#17becf']
# i1 = np.argmin(np.abs(psi1/pi-1.05))
# leg = f"$\\beta/\pi$: {psi1[i1]/pi:4.2f}"
# x, y = det/DOmega, pot_0[:,i1]-pot_pi[:,i1]
# plots(ax3,1,'$\delta/\Delta\Omega$','$\Delta W$',x,y,lab=leg)
# i1 = np.argmin(np.abs(psi1/pi-1.0))
# leg = f"$\\beta/\pi$: {psi1[i1]/pi:4.2f}"
# x, y = det/DOmega, pot_0[:,i1]-pot_pi[:,i1]
# plots(ax3,1,'$\delta/\Delta\Omega$','$\Delta W$',x,y,'k',lab=leg)
# i1 = np.argmin(np.abs(psi1/pi-1.1))
# leg = f"$\\beta/\pi$: {psi1[i1]/pi:4.2f}"
# x, y = det/DOmega, pot_0[:,i1]-pot_pi[:,i1]
# plots(ax3,1,'$\delta/\Delta\Omega$','$\Delta W$',x,y,'r',lab=leg)
# # plots(ax3,1,'$\delta/\Delta\Omega$','$\Delta W$',x,pot_0[:,i1])
# # ax3.axhline(y=0, color='k', linestyle='--',lw=0.5)
# ax3.set_ylim(-0.044,0.044)
# figname = 'dW_vs_det_beta_pi' # 'deltaV_vs_dpsi_const_eps3_02'
# fig3.savefig(f'{savefigPath}/{figname}.png', bbox_inches='tight', dpi=300)
# fig3.savefig(f'{savefigPath}/{figname}.pdf', bbox_inches='tight')



plt.show()