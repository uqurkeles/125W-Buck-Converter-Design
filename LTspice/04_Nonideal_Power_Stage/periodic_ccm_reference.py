"""Exact periodic CCM reference, not an LTspice execution.
Run with Python, NumPy and SciPy. Linear ideal switching topology:
no gate, transition, device capacitance, switching or auxiliary losses.
"""
import numpy as np
from scipy.linalg import expm
from scipy.integrate import trapezoid

def case(vg, p, stress):
    R = 196/p
    I = 14/R
    rf, rq, rd, vf, rl = .021397, .010, .020, .45, .017
    rcf, rc, damp, Cd = .0099423, .02321, .38, 272e-6
    L, C, Lf, Cf, f = ((26.4e-6, 54.4e-6, 8e-6, 60.5028e-6, 190e3)
                       if stress else (33e-6, 68e-6, 10e-6, 68e-6, 201e3))
    a, b, c = rf*I, vg+vf+(rd-rq)*I, 14+vf+(rd+rl)*I
    d = 2*c/(b+np.sqrt(b*b-4*a*c))
    def values(x, on):
        i_f, vc_f, vc_d, i_l, vc_o = x
        v_f = (rcf*damp*(i_f-on*i_l)+damp*vc_f+rcf*vc_d)/(damp+rcf)
        v_o = R*(vc_o+rc*i_l)/(R+rc)
        i_damp = (v_f-vc_d)/damp
        i_cf = i_f-on*i_l-i_damp
        i_co = i_l-v_o/R
        v_sw = v_f-rq*i_l if on else -vf-rd*i_l
        return v_f, v_o, i_damp, i_cf, i_co, v_sw
    def dx(x,on):
        i_f, _, _, i_l, _ = x
        v_f,v_o,i_damp,i_cf,i_co,v_sw = values(x,on)
        return np.array([(vg-rf*i_f-v_f)/Lf, i_cf/Cf, i_damp/Cd,
                         (v_sw-v_o-rl*i_l)/L, i_co/C])
    def mat(on):
        z = dx(np.zeros(5),on)
        M = np.zeros((6,6))
        M[:5,:5] = np.column_stack([dx(e,on)-z for e in np.eye(5)])
        M[:5,5] = z
        return M
    M1,M0 = mat(1),mat(0)
    P1,P0 = expm(M1*d/f),expm(M0*(1-d)/f)
    P = P0@P1
    x0 = np.r_[np.linalg.solve(np.eye(5)-P[:5,:5],P[:5,5]),1.]
    x1 = P1@x0
    # Include both sides of instantaneous switching edges. Duplicate time
    # points carry zero weight in numerical integration.
    t_all=[]; rows=[]
    for on, M, x, t0, dt in [(1,M1,x0,0,d/f),(0,M0,x1,d/f,(1-d)/f)]:
        ts=np.linspace(0,dt,1001)
        Q=expm(M*(ts[1]-ts[0]))
        for t in ts:
            i_f,_,_,i_l,_=x[:5]
            v_f,v_o,i_damp,i_cf,i_co,_=values(x[:5],on)
            loss=rf*i_f**2+rl*i_l**2+rcf*i_cf**2+damp*i_damp**2+rc*i_co**2+(rq*i_l**2 if on else vf*i_l+rd*i_l**2)
            rows.append([i_f,i_l,v_o,v_f,vg*i_f,v_o*v_o/R,loss])
            t_all.append(t+t0)
            x=Q@x
    y=np.array(rows); t=np.array(t_all)
    avg=trapezoid(y,t,axis=0)*f
    assert y[:,1].min()>0, "CCM assumption violated"
    assert abs(avg[4]-avg[5]-avg[6])<1e-5, "Power balance mismatch"
    return [vg,p,stress,d,avg[2],np.ptp(y[:,2])*1e3,np.ptp(y[:,0])*1e3,
             y[:,1].min(),y[:,1].max(),avg[4],avg[5],avg[6],100*avg[5]/avg[4]]

if __name__=="__main__":
    print("Vin Pnom stress D Vout Vout_pp_mV Isource_pp_mA ILmin ILmax Pin Pout Ploss eta_conduction_pct")
    for v in (24,28,36):
        for p in (50,125):
            for s in (0,1):
                vals=case(v,p,s)
                print(" ".join(f"{v:.6f}" for v in vals))
