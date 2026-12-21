% CTRL-003: Input-filter interaction; analytic frequency screening.
% Exact hypothesized delay in frequency domain, not switching simulation.
clear; clc; close all;
f=logspace(0,5,20000); s=2j*pi*f; Td=2.5e-6;
K=2439.84; H=K*(1+s/(2*pi*1300)).^2./(14*s.*(1+s/(2*pi*80000)).*(1+s/(2*pi*100000))).*exp(-s*Td);
figure; ax1=subplot(2,1,1); hold on; grid on; set(gca,'XScale','log'); ylabel('Impedance (ohm)'); set(gca,'YScale','log');
ax2=subplot(2,1,2); hold on; grid on; set(gca,'XScale','log'); ylabel('Minor loop (dB)'); xlabel('Hz');
Zf=filterZ(s,10e-6,68e-6,.0099423,.38,272e-6);
Zu=filterZ(s,10e-6,68e-6,.0099423,.38,0);
loglog(ax1,f,abs(Zf),'k','LineWidth',2); loglog(ax1,f,abs(Zu),'k--');
labels={'Damped filter','Undamped filter'}; names={};
for V=[24 36]
 for P=[50 125]
  [Y,T,Tf]=plant(s,H,V,P,33e-6,68e-6,.02321,Zf);
  [m,k]=max(abs(Zf.*Y)); [mu,~]=max(abs(Zu.*Y));
  [fc,pm]=crossings(f,T); [fcf,pmf]=crossings(f,Tf);
  fprintf('%g V %g W: peak ratio %.5f at %.1f Hz; undamped %.4f; fc/PM %.1f/%.2f -> %.1f/%.2f\n',V,P,m,f(k),mu,fc,pm,fcf,pmf);
  loglog(ax1,f,1./abs(Y)); semilogx(ax2,f,20*log10(abs(Zf.*Y)));
  names{end+1}=sprintf('%gV/%gW',V,P);
 end
end
legend(ax1,[labels names],'Location','best'); legend(ax2,names,'Location','best'); yline(ax2,0,'--'); yline(ax2,-6,':');
% 5184 illustrative combinations; same exact (not rounded) compensation.
f=logspace(0,5,2000); s=2j*pi*f;
H=K*(1+s/(2*pi*1300)).^2./(14*s.*(1+s/(2*pi*80000)).*(1+s/(2*pi*100000))).*exp(-s*Td);
worst=0; n=0; worstcase=[];
for V=[24 36]
 for P=[50 125]
  for L=[26.4 33 39.6]*1e-6
   for C=[54.4 68 81.6]*1e-6
    for rc=[0 .02321]
     for Lf=[8 10 12]*1e-6
      for Cf=[60.5028 68 81.6]*1e-6
       for rcf=[0 .0099423]
        for Rd=[.304 .456]
         for Cd=[217.6 326.4]*1e-6
          Zf=filterZ(s,Lf,Cf,rcf,Rd,Cd);
          Y=plant(s,H,V,P,L,C,rc,Zf);
          [m,k]=max(abs(Zf.*Y)); n=n+1;
          if m>worst, worst=m; worstcase=[V P L C rc Lf Cf rcf Rd Cd f(k)]; end
         end
        end
       end
      end
     end
    end
   end
  end
 end
end
fprintf('%d cases, max ratio %.6f (%.2f dB)\n',n,worst,20*log10(worst)); disp(worstcase);
% Magnitude separation is a sufficient criterion only if subsystems are
% internally stable and the inequality holds over all relevant frequencies.
function Zf=filterZ(s,Lf,Cf,rcf,Rd,Cd)
 Zf=1./(1./(.011397+s*Lf)+s*Cf./(1+s*rcf*Cf)+s*Cd./(1+s*Rd*Cd));
end
function [Y,T,Tf]=plant(s,H,V,P,L,C,rc,Zf)
 R=196/P; I=P/14; rf=.011397; B=V+.45+.01*I; q=14+.45+.032*I;
 D=2*q/(B+sqrt(B^2-4*I*rf*q)); E=V-rf*D*I+.45+.01*I; rb=.032-.01*D;
 Zp=R*(1+s*rc*C)./(1+s*C*(R+rc)); Z=rb+s*L+Zp;
 T=H.*E.*Zp./Z;
 Y=(D^2-D*I*H.*Zp)./(Z+H.*E.*Zp);
 Tf=H.*Zp.*(E-D*I*Zf)./(Z+D^2*Zf);
end
function [fc,pm]=crossings(f,T)
 a=20*log10(abs(T)); ph=unwrap(angle(T))*180/pi;
 idx=find(a(1:end-1).*a(2:end)<0); fc=[]; pm=[];
 for i=idx
  fc(end+1)=exp(interp1(a(i:i+1),log(f(i:i+1)),0)); %#ok<AGROW>
  pm(end+1)=180+interp1(a(i:i+1),ph(i:i+1),0); %#ok<AGROW>
 end
end
