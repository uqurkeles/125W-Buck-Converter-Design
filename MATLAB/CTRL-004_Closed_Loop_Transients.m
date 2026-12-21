% CTRL-004: nonlinear averaged CCM transient screening (not switching).
% MATLAB + Control System Toolbox; time normalized by 1e5 s^-1.
clear; clc; close all;
S=1e5; K=2439.84; Td=2.5e-6; s=tf('s');
H=(K/(14*S))*(1+s*S/(2*pi*1300))^2/(s*(1+s*S/(2*pi*80000))*(1+s*S/(2*pi*100000)));
[nd,dd]=pade(Td*S,2); [A,B,C,D0]=ssdata(ss(H*tf(nd,dd)));
assert(abs(D0)<1e-10,'Expected strictly proper controller');
p=[33e-6 68e-6 .02321 10e-6 68e-6 .0099423 .38 272e-6];
stress=[39.6e-6 54.4e-6 0 12e-6 60.5028e-6 0 .456 217.6e-6];
cases=[24 50 24 125;24 125 24 50;36 50 36 125;36 125 36 50;24 50 36 50;36 50 24 50;24 125 36 125;36 125 24 125];
t=linspace(0,100,4001); opt=odeset('RelTol',1e-9,'AbsTol',1e-10,'MaxStep',.2);
fprintf('V0 P0 V1 P1: minV maxV settle_us minD maxD minIL maxIL minRail maxRail\n');
for set=1:2
 if set==1, par=p; N=8; else, par=stress; N=4; end
 figure('Name',sprintf('CTRL-004 set %d',set)); tiledlayout(2,1); ax1=nexttile; hold on; grid on; ylabel('Vout (V)'); ax2=nexttile; hold on; grid on; ylabel('Duty'); xlabel('Time (us)');
 for k=1:N
  V0=cases(k,1); P0=cases(k,2); V1=cases(k,3); P1=cases(k,4);
  [x0,d0]=initial(V0,P0,size(A,1));
  fun=@(t,x) rhs(x,V1,P1,par,d0,A,B,C,S);
  [tt,xx]=ode45(fun,t,x0,opt);
  y=zeros(numel(tt),3);
  for i=1:numel(tt), [~,y(i,:)]=rhs(xx(i,:).',V1,P1,par,d0,A,B,C,S); end
  v=y(:,1); d=y(:,2); rail=y(:,3); last=find(abs(v-14)>.42,1,'last');
  if isempty(last), settle=0; elseif last==numel(tt), settle=NaN; else, settle=tt(last+1)/S*1e6; end
  fprintf('%g %g %g %g: %.5f %.5f %.2f %.5f %.5f %.5f %.5f %.5f %.5f\n',V0,P0,V1,P1,min(v),max(v),settle,min(d),max(d),min(xx(:,4)),max(xx(:,4)),min(rail),max(rail));
  label=sprintf('%gV/%gW to %gV/%gW',V0,P0,V1,P1);
  plot(ax1,tt/S*1e6,v,'DisplayName',label); plot(ax2,tt/S*1e6,d,'DisplayName',label);
 end
 yline(ax1,13.58,':'); yline(ax1,14.42,':'); yline(ax1,11.2,'--'); yline(ax1,16.8,'--'); legend(ax1,'Location','best');
end
% Numerical Jacobian of complete unsaturated model at nominal equilibria.
for V=[24 36]
 for P=[50 125]
  [x,d0]=initial(V,P,size(A,1)); F=@(z) rhs(z,V,P,p,d0,A,B,C,S);
  n=length(x); J=zeros(n); h=1e-6;
  for i=1:n, e=zeros(n,1); e(i)=h; J(:,i)=(F(x+e)-F(x-e))/(2*h)*S; end
  fprintf('V=%g P=%g max Re pole=%.3f 1/s\n',V,P,max(real(eig(J))));
  assert(max(real(eig(J)))<0,'Nominal model unstable');
 end
end
% Limits: averaged CCM, fixed resistances, ideal source and sensing, Padé(2)
% delay, no actual current limit, no anti-windup, no switching/ESL/thermal.
% Line steps that approach zero current may leave CCM and need switched model.
function [x,d]=initial(V,P,n)
 I=P/14; rf=.011397; b=V+.45+.01*I; q=14+.45+.032*I;
 d=2*q/(b+sqrt(b^2-4*I*rf*q)); vl=V-rf*d*I;
 x=[d*I;vl;vl;I;14;zeros(n,1)];
end
function [dx,y]=rhs(x,V,P,p,d0,A,B,C,S)
 L=p(1); Co=p(2); rc=p(3); Lf=p(4); Cf=p(5); rcf=p(6); Rd=p(7); Cd=p(8); rf=.011397;
 R=196/P; i_f=x(1); vf=x(2); vd=x(3); i=x(4); vc=x(5);
 d=min(.9,max(0,d0+C*x(6:end)));
 vl=(rcf*Rd*(i_f-d*i)+Rd*vf+rcf*vd)/(Rd+rcf);
 id=(vl-vd)/Rd; icf=i_f-d*i-id; vo=R/(R+rc)*(vc+rc*i);
 dx=[[(V-rf*i_f-vl)/Lf;icf/Cf;id/Cd;(d*vl-(1-d)*.45-vo-(.032-.01*d)*i)/L;(i-vo/R)/Co]/S; A*x(6:end)+B*(14-vo)];
 y=[vo d vl];
end
