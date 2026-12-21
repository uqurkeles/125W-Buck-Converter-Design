% CTRL-001: Section 3.4 local buck plant frequency response
% MATLAB + Control System Toolbox. Analytical model, no switching simulation.
clear; clc; close all;
s = tf('s');
Vo=14; L=33e-6; C=68e-6; rc=23.21e-3;
rL=12e-3; rQ=10e-3; rD=20e-3; rf=11.397e-3; VF=0.45;
fs=200e3; f=logspace(1,5,2000); w=2*pi*f;
Gvd=cell(4,1); labels=cell(4,1); n=0;
fprintf('Vin Pout Duty f0_Hz zeta peak_dB DC_dB\n');
for Vg=[24 36]
    for P=[50 125]
        n=n+1; R=Vo^2/P; I=P/Vo;
        A=I*rf; B=Vg+VF-I*(rQ-rD); K=Vo+VF+I*(rL+rD);
        D=2*K/(B+sqrt(B^2-4*A*K));
        Vlocal=Vg-rf*D*I;
        rb=rL+D*rQ+(1-D)*rD;
        E=Vlocal+VF-I*(rQ-rD);
        den=L*C*(R+rc)*s^2+(L+C*rb*(R+rc)+R*C*rc)*s+R+rb;
        Gvd{n}=E*R*(1+s*rc*C)/den;
        labels{n}=sprintf('%g V / %g W',Vg,P);
        a2=L*C*(R+rc); a1=L+C*rb*(R+rc)+R*C*rc; a0=R+rb;
        h=squeeze(freqresp(Gvd{n},w));
        fprintf('%g %g %.6f %.2f %.4f %.2f %.2f\n',Vg,P,D,sqrt(a0/a2)/(2*pi),a1/(2*sqrt(a0*a2)),20*log10(max(abs(h))),20*log10(dcgain(Gvd{n})));
    end
end
opts=bodeoptions; opts.FreqUnits='Hz'; opts.Grid='on';
figure('Name','CTRL-001 operating corners');
bodeplot(Gvd{:},w,opts); legend(labels,'Location','best');
% Last loop iteration = 36 V / 125 W.
Gvg=D*R*(1+s*rc*C)/den;
Zo=R*(rb+s*L)*(1+s*rc*C)/den;
Zin=den/(D^2*(1+s*C*(R+rc)));
figure('Name','CTRL-001 line-to-output'); bodeplot(Gvg,w,opts);
figure('Name','CTRL-001 output impedance'); bodeplot(Zo,w,opts);
figure('Name','CTRL-001 input impedance'); bodeplot(Zin,w,opts);
figure('Name','CTRL-001 pole zero map'); pzmap(Gvd{:}); grid on; legend(labels,'Location','best');
% 0.01 duty perturbation, local input fixed.
figure('Name','CTRL-001 small duty step'); step(0.01*Gvd{4},0:1e-6:2e-3); grid on;
% Illustrative sensitivity only; not guaranteed component tolerances.
figure('Name','CTRL-001 LC ESR sensitivity');
hold on; names={};
for Lt=[26.4 33 39.6]*1e-6
    for Ct=[54.4 68 81.6]*1e-6
        for rt=[0 23.21e-3]
            dt=Lt*Ct*(R+rt)*s^2+(Lt+Ct*rb*(R+rt)+R*Ct*rt)*s+R+rb;
            gt=E*R*(1+s*rt*Ct)/dt;
            h=squeeze(freqresp(gt,w));
            semilogx(f,20*log10(abs(h)));
        end
    end
end
set(gca,'XScale','log'); grid on; xlabel('Frequency (Hz)'); ylabel('Magnitude (dB)');
title('Illustrative L/C/ESR sweep at 36 V / 125 W');
% State-space vs transfer function cross-check (local input, fixed bias).
k=R/(R+rc); b=R*rc/(R+rc);
A=[-(rb+b)/L -k/L; k/C -1/(C*(R+rc))];
B=[E/L D/L b/L; 0 0 -k/C];
H=[b k]; J=[0 0 -b];
sys=ss(A,B,H,J);
fcheck=[0 100 1000 3364.777 10000 20000]; err=0;
for fk=fcheck
    q=2*pi*1i*fk; z=H*((q*eye(2)-A)\B)+J;
    ref=[evalfr(Gvd{4},q) evalfr(Gvg,q) -evalfr(Zo,q)];
    err=max(err,max(abs(z-ref)./max(abs(ref),1e-12)));
end
fprintf('Maximum relative complex discrepancy = %.3g\n',err);
assert(err<1e-9,'Analytical representations disagree.');
% Averaging is most reliable well below fs; >fs/10 is screening only.
