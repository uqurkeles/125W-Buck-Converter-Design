% CTRL-002: voltage-mode Type III compensator, local averaged CCM plant.
% MATLAB + Control System Toolbox. No actual PWM/filter/op-amp model.
clear; clc; close all;
s=tf('s'); Vo=14; beta=2.5/Vo; Gm=1/2.5; Td=2.5e-6;
L=33e-6; C=68e-6; rc=23.21e-3;
fc0=8000; fz=1300; fp1=80000; fp2=100000;
wz=2*pi*fz; wp1=2*pi*fp1; wp2=2*pi*fp2;
F=(1+s/wz)^2/(s*(1+s/wp1)*(1+s/wp2));
P0=buckplant(s,36,125,L,C,rc);
K=1/abs(evalfr(beta*Gm*P0*F,2j*pi*fc0));
Gc=K*F;
R1=10e3; Csum=1/(K*R1); C1=Csum*(1-fz/fp1); C2=Csum*fz/fp1;
R2=1/(2*pi*fz*C1); R3=R1*fz/(fp2-fz); C3=1/(2*pi*fp2*R3);
fprintf('K %.6f s^-1; R1 %.3f R2 %.3f R3 %.3f ohm; C1 %.3f C2 %.3f C3 %.3f nF\n',K,R1,R2,R3,C1*1e9,C2*1e9,C3*1e9);
% Exact impedance-network transfer function vs normalized compensator.
Gcx=network(s,R1,R2,R3,C1,C2,C3);
f=logspace(0,5,10000); w=2*pi*f;
assert(max(abs(squeeze(freqresp(Gcx-Gc,w)))./max(abs(squeeze(freqresp(Gc,w))),1e-12))<1e-8);
% Illustrative standard-value rounding, not an approved BOM.
Gr=network(s,10e3,3010,133,39e-9,680e-12,12e-9);
fprintf('Nominal corners: Vin Pout exact_fc_Hz PM_no_delay PM_delay rounded_fc_Hz rounded_PM_delay\n');
figure('Name','CTRL-002 nominal corner loops'); 
a1=subplot(2,1,1); hold on; grid on; set(gca,'XScale','log'); ylabel('Magnitude (dB)');
a2=subplot(2,1,2); hold on; grid on; set(gca,'XScale','log'); ylabel('Phase (deg)'); xlabel('Frequency (Hz)');
labels={};
for V=[24 36]
 for P=[50 125]
  plant=buckplant(s,V,P,L,C,rc); T=beta*Gm*Gc*plant; Tr=beta*Gm*Gr*plant;
  [cross,pm0,pm]=crossings(T,f,Td);
  [cr,~,pr]=crossings(Tr,f,Td);
  fprintf('%g %g %.2f %.2f %.2f %.2f %.2f\n',V,P,cross,pm0,pm,cr,pr);
  h=squeeze(freqresp(T,w));
  semilogx(a1,f,20*log10(abs(h)));
  semilogx(a2,f,unwrap(angle(h))*180/pi-360*f(:)*Td);
  labels{end+1}=sprintf('%g V / %g W',V,P);
 end
end
yline(a1,0,'--'); yline(a2,-180,'--'); legend(a1,labels,'Location','best');
% 72 discrete plant points, no PWM gain or compensator component tolerances.
for which=1:2
 if which==1, comp=Gc; else, comp=Gr; end
 rows=[]; maxReal=-Inf;
 for V=[24 36]
  for P=[50 125]
   for Lt=[26.4 33 39.6]*1e-6
    for Ct=[54.4 68 81.6]*1e-6
     for rt=[0 rc]
      plant=buckplant(s,V,P,Lt,Ct,rt); T=beta*Gm*comp*plant;
      [cross,pm0,pm]=crossings(T,f,Td);
      assert(numel(cross)==1,'Multiple or missing gain crossovers; inspect allmargin/Nyquist.');
      rows(end+1,:)=[V P Lt Ct rt cross pm0 pm]; %#ok<SAGROW>
      maxReal=max(maxReal,max(real(pole(feedback(T,1)))));
     end
    end
   end
  end
 end
 [minPM,idx]=min(rows(:,8));
 fprintf('Candidate %d: %d cases; crossover %.2f--%.2f Hz; min delayed PM %.2f deg; worst point:\n',which,size(rows,1),min(rows(:,6)),max(rows(:,6)),minPM);
 disp(rows(idx,:));
 fprintf('Max real part, no-delay closed-loop rational poles: %.3f rad/s\n',maxReal);
 assert(maxReal<0,'No-delay rational model has unstable poles.');
end
% Delay in phase screening represents a hypothesized 2.5 us, not verified.
% Do not infer complete closed-loop stability with filter, PWM, or actual
% op-amp dynamics from this local calculation. Section 3.6 adds filter.
function G=buckplant(s,V,P,L,C,rc)
 Vo=14; rL=12e-3; rQ=10e-3; rD=20e-3; rf=11.397e-3; VF=.45;
 R=Vo^2/P; I=P/Vo;
 a=I*rf; b=V+VF-I*(rQ-rD); q=Vo+VF+I*(rL+rD);
 D=2*q/(b+sqrt(b^2-4*a*q)); E=V-rf*D*I+VF-I*(rQ-rD);
 rb=rL+D*rQ+(1-D)*rD;
 den=L*C*(R+rc)*s^2+(L+C*rb*(R+rc)+R*C*rc)*s+R+rb;
 G=E*R*(1+s*rc*C)/den;
end
function G=network(s,R1,R2,R3,C1,C2,C3)
 G=(1+s*R2*C1)*(1+s*(R1+R3)*C3)/(s*R1*(C1+C2)*(1+s*R2*C1*C2/(C1+C2))*(1+s*R3*C3));
end
function [cross,pm0,pm]=crossings(T,f,Td)
 h=squeeze(freqresp(T,2*pi*f)); db=20*log10(abs(h)); phi=unwrap(angle(h))*180/pi;
 idx=find(db(1:end-1).*db(2:end)<0);
 cross=zeros(1,numel(idx)); pm0=cross; pm=cross;
 for k=1:numel(idx)
  i=idx(k);
  cross(k)=fzero(@(x) abs(evalfr(T,2j*pi*x))-1,[f(i),f(i+1)]);
  pm0(k)=180+interp1(f,phi,cross(k));
  pm(k)=pm0(k)-360*cross(k)*Td;
 end
end
