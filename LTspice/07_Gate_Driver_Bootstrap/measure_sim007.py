"""Postprocess SIM-007 LTspice RAW waveforms and screening comparisons."""
import csv
import math
from array import array
from bisect import bisect_left
import re
from pathlib import Path
import sys
import statistics as stats

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "06_Closed_Loop_Control"))
import measure_sim006 as common
common.ROOT = ROOT
A = "SIM-007A_Bootstrap"
B = {"bias":"SIM-007B_HB_Current_Sensitivity", "settle":"SIM-007B_Settling"}.get(sys.argv[1], "SIM-007B_Gate_Driver")
RUNS = [[0,24,50,0,10,470,3.3],[0,24,125,0,10,470,3.3],[0,36,50,0,10,470,3.3],[0,36,125,0,10,470,3.3],[1,24,50,0,10,470,3.3],[1,24,125,0,10,470,3.3],[1,36,50,0,10,470,3.3],[1,36,125,0,10,470,3.3],[1,28,50,0,10,470,3.3],[1,28,125,0,10,470,3.3],[1,24,50,1,10,470,3.3],[1,24,125,1,10,470,3.3],[1,36,50,1,10,470,3.3],[1,36,125,1,10,470,3.3],[1,28,50,1,10,470,3.3],[1,28,125,1,10,470,3.3],[1,24,125,0,10,470,4.7],[1,24,125,0,10,470,6.8],[1,24,125,0,10,470,10],[1,24,125,0,10,220,3.3],[1,24,125,0,10,220,4.7],[1,24,125,0,10,220,6.8],[1,24,125,0,10,220,10],[1,36,125,0,10,470,4.7],[1,36,125,0,10,470,6.8],[1,36,125,0,10,470,10],[1,36,125,0,10,220,3.3],[1,36,125,0,10,220,4.7],[1,36,125,0,10,220,6.8],[1,36,125,0,10,220,10],[2,24,50,0,10,470,3.3],[2,24,125,0,10,470,3.3],[2,36,50,0,10,470,3.3],[2,36,125,0,10,470,3.3],[1,36,125,0,2,470,3.3],[1,36,125,0,1,470,3.3]]
PER = 4.975123e-6


def difference(wave, upper, lower):
    return array("d", (a-b for a,b in zip(wave[upper],wave[lower])))


def metrics(t, x, a, b):
    i,j = bisect_left(t,a),bisect_left(t,b)
    return min(x[i:j]),max(x[i:j]),common.average(x,t,i,j)


def panels(wave, signals, a, b, label):
    result = []
    for signal, units, color, refs in signals:
        x,y = common.reduce_trace(wave,signal,a,b)
        result.append((label+" | "+units,"ms",(a*1000,b*1000),[(x,y,color)],94,refs))
    return result


def acases():
    with (ROOT / "bootstrap_reference.csv").open() as src:
        refs = list(csv.DictReader(src))
    cases = ["cold / supply ready","cold / 5 us supply ramp","precharged capacitor","14 V HS prebias",
             "87% duty","89.864% duty","89.864% with skipped recharge","negative HS sensitivity","11.7 V sensitivity","12.3 V sensitivity"]
    rows, plots = [],[]
    for run,wave in enumerate(common.read_raw(A)):
        t = wave["time"]
        boot = wave["BOOT"] = difference(wave,"V(hb)","V(hs)")
        wave["HOHS"] = difference(wave,"V(ho)","V(hs)")
        bmin,bmax,_ = metrics(t,boot,39*PER,40*PER)
        pmin,pmax,_ = metrics(t,boot,38*PER,39*PER)
        il=wave["I(BCHG)"]
        ready=wave["V(ready)"]
        rises,falls=common.edges(t,ready,2.5)
        te = bisect_left(t,39*PER)
        recharge = sum(t[k+1]-t[k] for k in range(te,len(t)-1) if il[k]>.001)*1e9
        ref=refs[run] if run<24 else {}
        mref=float(ref["Vboot_min_V"]) if ref else None
        xref=float(ref["Vboot_max_V"]) if ref else None
        rows.append(dict(run=run, model="generic charge-budget fixture", test="periodic reference" if ref else cases[run-24],
                         qcycle_nC=ref.get("qcycle_nC",""),Cboot_nF=ref.get("Cboot_nF",""),Rcharge_ohm=ref.get("Rcharge_ohm",""),
                         recharge_command_ns=ref.get("recharge_ns",""),boot_min_V=bmin,boot_max_V=bmax,previous_min_V=pmin,previous_max_V=pmax,
                         min_ref_V=mref,max_ref_V=xref,min_error_mV=(bmin-mref)*1000 if ref else "",
                         max_error_mV=(bmax-xref)*1000 if ref else "", AC_match="PASS" if ref and max(abs(bmin-mref),abs(bmax-xref))<=.01 else ("FAIL" if ref else ""),
                         global_min_V=min(boot),global_max_V=max(boot), recharge_peak_A=max(il), recharge_actual_last_ns=recharge,
                         initial_ready=int(ready[0]>2.5),first_ready_us=rises[0]*1e6 if rises else (0 if ready[0]>2.5 else ""),ready_dropouts=len(falls),
                         skip_min_V=metrics(t,boot,30e-6,80e-6)[0] if run==30 else "",
                         screen_10V="PASS" if bmin>=10 else "FAIL",screen_17V="PASS" if max(boot)<=17 else "FAIL"))
        if run in (7,24,27,30,31):
            a,b=(190e-6,199e-6) if run==7 else (0,24e-6)
            if run==30:
                a,b=24e-6,90e-6
            plots.extend(panels(wave,[("BOOT","HB-HS (V)","#166aa0",[10]),("V(hs)","HS (V)","#784dac",[]),
                                     ("HOHS","HO-HS (V)","#338264",[]),("I(BCHG)","Recharge (A)","#aa5935",[])],a,b,str(run)))
    common.csv_out(A+"_measurements.csv",rows)
    common.graph(A+"_waveforms.svg","SIM-007A | Bootstrap fixture",plots)
    print("A",len(rows),"minimum/maximum match error mV",max(max(abs(r["min_error_mV"]),abs(r["max_error_mV"])) for r in rows[:24]),
          "periodic screens failed",sum(r["screen_10V"]=="FAIL" for r in rows[:24]),flush=True)


def interp(t, a, k, level):
    return t[k]+(t[k+1]-t[k])*(level-a[k])/(a[k+1]-a[k])


def durations(t, flags, i, j):
    return math.fsum(t[k+1]-t[k] for k in range(i,j-1) if flags(k))


def latebase():
    path=ROOT.parent/"06_Closed_Loop_Control"/"SIM-006B_Closed_Loop_measurements.csv"
    with path.open() as src:
        return {(row["stage"],int(row["vin_V"]),int(row["initial_load_W"]),int(row["case_id"])):row
                for row in csv.DictReader(src) if row["max_step_ns"]=="20"}


def measure_b(w, run, baseline):
    mode,vin,load,case,dt,cb,rg = RUNS[run]
    t=w["time"]
    end=5e-3 if mode==2 else 1.8e-3
    if t[-1]<end-1e-8:
        return dict(run=run,mode=mode,vin=vin,load=load,case=case,maxstep_ns=dt,Cboot_nF=cb,Rg_ohm=rg,
                    status="SIMULATION_INCOMPLETE",completed_ms=t[-1]*1e3)
    reset=common.edges(t,w["V(reset)"],2.5)[1]
    hi=w["V(hi)"]
    vo=w["V(out)"]
    vs=w["V(sw)"]
    vdd=w["V(vdd)"]
    boot=w["BOOT"]=difference(w,"V(hb)","V(sw)")
    gs=w["VGS"]=difference(w,"V(g)","V(sw)")
    ho=w["HOHS"]=difference(w,"V(ho)","V(sw)")
    ds=w["VDS"]=difference(w,"V(drain)","V(sw)")
    ds_norm=array("d",(v/max(1,f) for v,f in zip(ds,w["V(filt)"])))
    ic=w["I(BCHG)"]
    ig=w["I(RGATE)"]
    id_=w["I(VMON)"]
    il=w["I(L1)"]
    vin_i=w["I(VIN)"]
    bias=w["I(VDD_SRC)"]
    bounds=reset[-41:]
    a,b=bounds[0],bounds[-1]
    i,j=bisect_left(t,a),bisect_left(t,b)
    span=t[j-1]-t[i]
    avg=lambda x:common.average(x,t,i,j)
    on=lambda k:hi[k]>2.5
    power=array("d",(d*c for d,c in zip(ds[i:j],id_[i:j])))
    def power_bucket(pred):
        return math.fsum((t[k+1]-t[k])*(power[k-i+1]+power[k-i])/2 for k in range(i,j-1) if pred(k))/span
    turning_high,turning_low=common.edges(t,hi,2.5)
    houp,hodn=common.edges(t,ho,2.5)
    gup,gdn=common.edges(t,gs,3)
    upds90,dnds90=common.edges(t,ds_norm,.9)
    upds10,dnds10=common.edges(t,ds_norm,.1)
    def following(values,when,window=500e-9):
        k=bisect_left(values,when)
        return values[k] if k<len(values) and values[k]-when<=window else None
    def lag(anchors,targets):
        return [1e9*(q-x) for x in anchors if a<=x<b and (q:=following(targets,x)) is not None]
    def interval(x1,x2,anchors):
        return [1e9*(second-first) for x in anchors if a<=x<b
                and (first:=following(x1,x)) is not None and (second:=following(x2,first)) is not None]
    def mean(vals):
        return stats.mean(vals) if vals else ""
    pulse_starts=[x for x in turning_high if a<=x<b]
    delivered=len([x for x in gup if a<=x<b])
    intended=[boot[k] for k in range(i,j) if on(k)]
    flat=[]
    for x in pulse_starts:
        y=following(turning_low,x,PER)
        if y and y-x>250e-9:
            lower,upper=bisect_left(t,x+200e-9),bisect_left(t,y-50e-9)
            if lower<upper:
                flat.append(min(gs[lower:upper]))
    plateau=[gs[k] for k in range(i,j) if on(k) and ds_norm[k]<.1]
    vols=metrics(t,vo,a,b)
    pp=vols[1]-vols[0]
    src_pp=max(vin_i[i:j])-min(vin_i[i:j])
    maxv=max(ds[i:j])
    blind=[]
    for x in turning_low:
        if a<=x<b:
            next_hi=following(turning_high,x,PER*3) or b
            l,r=bisect_left(t,x+200e-9),bisect_left(t,min(next_hi,b))
            if l<r:
                blind.append(max(gs[l:r]))
    dpos=durations(t,lambda k:ic[k]>.001,i,j)
    ref=baseline.get(("B1" if mode==0 else "B2",vin,load,case),{})
    row=dict(run=run, mode=mode,vin=vin,load=load,case=case,maxstep_ns=dt,Cboot_nF=cb,Rg_ohm=rg,status="COMPLETE",
             completed_ms=t[-1]*1e3,model="generic VDMOS + behavioral driver"+(" / CALC-110 bias split" if sys.argv[1]=="bias" else ""),vout_avg_V=vols[2],vout_pp_mV=pp*1000,isource_pp_mA=src_pp*1000,
             il_min_A=min(il[i:j]),il_max_A=max(il[i:j]),duty_HI_pct=100*durations(t,on,i,j)/span,
             VGS_min_V=min(gs[i:j]),VGS_max_V=max(gs[i:j]),VGS_on_min_V=min(plateau) if plateau else "",
             VGS_flat_min_V=min(flat) if flat else "", VGS_flat_screen="PASS" if flat and min(flat)>=10 else "FAIL",
             Vboot_min_V=min(boot[i:j]),Vboot_max_V=max(boot[i:j]),Vboot_on_min_V=min(intended) if intended else "",
             boot_conduction_mean_ns=dpos*1e9/40,bootstrap_peak_A=max(ic[i:j]),diode_peak_A=max(w["I(D1)"][i:j]),
             gate_src_peak_A=max(ig[i:j]),gate_sink_peak_A=-min(ig[i:j]),
             gate_charge_positive_nC=1e9*sum(max(ig[k],0)*(t[k+1]-t[k]) for k in range(i,j-1))/40,
             VDS_peak_V=maxv,HO_rise_delay_ns=mean(lag(turning_high,houp)),HO_fall_delay_ns=mean(lag(turning_low,hodn)),
             VGS_3V_rise_delay_ns=mean(lag(turning_high,gup)),VGS_3V_fall_delay_ns=mean(lag(turning_low,gdn)),
             VDS_90to10_ns=mean(interval(dnds90,dnds10,turning_high)),VDS_10to90_ns=mean(interval(upds10,upds90,turning_low)),
             unwanted_off_VGS_peak_V=max(blind) if blind else "", off_VGS_screen="PASS" if blind and max(blind)<3 else "FAIL", HI_pulses=len(pulse_starts),gate_pulses=delivered,
             driver_input_W=-avg(array("d",(a*b for a,b in zip(vdd,bias)))),
             MOS_terminal_W=power_bucket(lambda k:True),MOS_lowVDS_on_W=power_bucket(lambda k:gs[k]>3 and ds_norm[k]<.1),
             MOS_remaining_terminal_W=power_bucket(lambda k:not(gs[k]>3 and ds_norm[k]<.1)),
             previous_vout_avg_V=metrics(t,vo,reset[-81],reset[-41])[2],
             Vout_screen="PASS" if 13.58<=vols[2]<=14.42 else "FAIL",
             ripple_screen="PASS" if pp<=.1 else "FAIL", source_screen="PASS" if src_pp<=.05 else "FAIL",
             duty_screen="PASS" if max(common.duty_cycles(bounds,turning_high,turning_low))<.9 else "FAIL",
             boot_lower_screen="PASS" if intended and min(intended)>=10 else "FAIL",
             boot_upper_screen="PASS" if max(boot[i:j])<=17 else "FAIL",
             vds_screen="PASS" if maxv<=64 else "FAIL",
             baseline_006_Vout_V=ref.get("Vout_avg_V",""),delta_006_Vout_mV=(vols[2]-float(ref["Vout_avg_V"]))*1e3 if ref else "",
             baseline_006_Vout_pp_mV=ref.get("Vout_pp_mV",""), baseline_006_Isource_pp_mA=ref.get("Isource_pp_mA",""))
    if mode==2:
        step=bisect_left(t,3e-3)
        mn,mx=min(vo[step:]),max(vo[step:])
        last=next((k for k in range(len(t)-1,step-1,-1) if not 13.58<=vo[k]<=14.42),None)
        with (ROOT.parent/"06_Closed_Loop_Control"/"SIM-006B_Closed_Loop_load_steps.csv").open() as src:
            refstep=next(r for r in csv.DictReader(src) if r["max_step_ns"]=="20" and int(r["vin_V"])==vin and int(r["from_W"])==load)
        step_on=[boot[k] for k in range(step,len(t)) if on(k)]
        step_bounds=[x for x in reset if x>=.003]
        step_duty=common.duty_cycles(step_bounds,turning_high,turning_low)
        row.update(step_Vout_min_V=mn,step_Vout_max_V=mx, step_IL_peak_A=max(il[step:]), step_VDS_peak_V=max(ds[step:]),
                   step_boot_on_min_V=min(step_on) if step_on else "",
                   step_boot_screen="PASS" if step_on and min(step_on)>=10 and max(boot[step:])<=17 else "FAIL",
                   step_duty_peak_pct=100*max(step_duty),step_HI_skips=sum(x<.001 for x in step_duty),
                   baseline_006_step_min_V=refstep["Vout_min_V"],baseline_006_step_max_V=refstep["Vout_max_V"],
                   baseline_006_step_return_us=refstep["R03_sustained_return_us"],
                   step_VGS_min_V=min(gs[step:]),step_VGS_max_V=max(gs[step:]),
                   step_boot_min_V=min(boot[step:]),step_boot_max_V=max(boot[step:]),
                   R03_return_us=0 if last is None else ((t[last+1]-.003)*1e6 if last+1<len(t) else "not returned"),
                   R05="PASS" if mn>=11.2 and mx<=16.8 else "FAIL")
    return row


def bcases():
    log=(ROOT/(B+".log")).read_text(errors="replace")
    runs=[int(k) for k in re.findall(r"(?im)^\.step run=(\d+)",log)]
    baseline=latebase()
    rows,plots,steps=[],[],[]
    for run,wave in zip(runs,common.read_raw(B)):
        row=measure_b(wave,run,baseline)
        rows.append(row)
        print(run,{k:row[k] for k in ["status","vout_avg_V","Vboot_on_min_V","VDS_peak_V","R05"] if k in row},flush=True)
        if row["status"]!="COMPLETE":
            continue
        axes=[("V(hi)","HI (V)","#8052aa",[]),("HOHS","HO-HS (V)","#4b937c",[]),("VGS","VGS (V)","#25855e",[]),
              ("BOOT","HB-HS (V)","#215e9f",[10]),("V(sw)","SW (V)","#303b83",[]),
              ("I(BCHG)","Recharge (A)","#bb6d2a",[]),("V(out)","VOUT (V)","#ad395d",[])]
        if run in (0,7,len(RUNS)-2,len(RUNS)-1) or (sys.argv[1]=="bias" and run==26) or (sys.argv[1]=="settle" and run==4):
            end=wave["time"][-1]
            plots.extend(panels(wave,axes,end-40e-6,end-20e-6,str(run)))
        if row["mode"]==2:
            steps.extend(panels(wave,[("V(out)","VOUT (V)","#ad395d",[11.2,16.8]),("BOOT","HB-HS (V)","#215e9f",[10]),
                                    ("I(L1)","IL (A)","#bb6d2a",[])],.00295,.00345,str(run)))
    keys=list(dict.fromkeys(k for r in rows for k in r))
    common.csv_out(B+("_open_loop.csv" if runs==[0,1,2,3] else "_measurements.csv"),[{k:r.get(k,"") for k in keys} for r in rows])
    if plots:
        common.graph(B+("_open_loop.svg" if runs==[0,1,2,3] else "_waveforms.svg"),"SIM-007B | Simulated switching",plots)
    if steps:
        common.csv_out(B+"_load_steps.csv",[{k:r.get(k,"") for k in keys} for r in rows if r["mode"]==2])
        common.graph(B+"_load_steps.svg","SIM-007B | Resistive load steps",steps)


if __name__=="__main__":
    (acases if sys.argv[1]=="a" else bcases)()