import json, os, csv, hashlib, glob, re, datetime
import sys
R=sys.argv[1] if len(sys.argv)>1 else '.'
M={'epyc9575f':'AMD EPYC 9575F','epyc9555':'AMD EPYC 9555'}
def J(p):
    out=[]
    for l in open(p):
        l=l.strip()
        if l:
            try: out.append(json.loads(l))
            except Exception: pass
    return out
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def tab(head,rows):
    s='| '+' | '.join(head)+' |\n|'+'|'.join('---' for _ in head)+'|\n'
    for r in rows: s+='| '+' | '.join(str(x) for x in r)+' |\n'
    return s+'\n'
def f(x,n=1): return f'{x:.{n}f}'
md=[]
A=md.append
A('# Results and logs\n')
A('This document lists the raw outputs and logs that come with the notebook `Hybrid_FHE_Experiments.ipynb`, and says which experiment produced each file and where the paper uses it. All numbers in the tables of Section 5 were read from the files in `results/` by a script when this document was made; none was typed by hand. A value from the paper is not repeated here: compare the tables with the paper.\n')
A('## 1. What is in the repository\n')
A('| Folder | Content |\n|---|---|\n| `results/epyc9575f/` | Result files of the runs on the main server (AMD EPYC 9575F, 27 usable cores); time stamps of 26 December 2026. |\n| `results/epyc9555/` | Result files of the runs on the second server (AMD EPYC 9555, 27 usable cores); time stamps of 27 December 2026. |\n| `results/lattice/` | Lattice-estimator output (`c16_rough`, `c16_full`). These are security estimates, not timings. |\n| `logs/epyc9575f/`, `logs/epyc9555/` | One log file per job (standard output and error of the process) and the job-runner log `progress.log`. |\n| `SHA256SUMS.txt` | SHA-256 value of every file in `results/` and `logs/`. |\n')
A('Within a machine folder, `run_status.tsv` has one line per job (name, exit code, seconds, command). `code_sha256.txt` lists the SHA-256 value of every source file used by the runs; the notebook checks its own source files against the same values.\n')
A('Result files are JSON lines (`.jsonl`, one record per run or per element group), JSON or CSV. Each record written by the experiment scripts carries a time stamp and the first 16 hexadecimal digits of the SHA-256 value of the script that wrote it (`script_sha256`).\n')
A('**Not part of the repository.** (i) One job that ran but is not used in the paper: `e7_costmodel` (an earlier cost model, replaced by `r13_cost_model.py`). Its result file and log are left out; its lines remain in `run_status.tsv` and `progress.log` of the first server. (ii) State files of the job runner (`done_*`) and the unfinished record file `c1_real.jsonl.partial`.\n')

# --- machine status
A('## 2. Runs, machines and status\n')
rows=[]
status={}
for m in M:
    p=f'{R}/results/{m}/run_status.tsv'
    st=[l.rstrip('\n').split('\t') for l in open(p)]
    st=[a for a in st if len(a)>=4]
    status[m]=st
    env=json.load(open(f'{R}/results/{m}/environment.json'))
    cpu=[l.split(':',1)[1].strip() for l in env['lscpu'].splitlines() if l.startswith('Model name')][0]
    times=[]
    for fn in glob.glob(f'{R}/results/{m}/**/*.jsonl',recursive=True):
        for r in J(fn):
            t=r.get('time')
            if isinstance(t,str) and re.match(r'\d{4}-\d\d-\d\d',t): times.append(t)
    rows.append([f'`{m}`',cpu,env['usable_cpus'],f"{env['ram_gib']:.0f}",env['ubuntu'],len(st),sum(1 for a in st if a[1]!='0'),min(times)[:16],max(times)[:16]])
A(tab(['Folder','Processor (lscpu)','Usable CPUs','RAM (GiB)','Ubuntu','Jobs in run_status.tsv','Jobs with non-zero exit code','First record','Last record'],rows))
A('Jobs of the first group (`epyc9575f`) were run in one notebook session, those of the second group (`epyc9555`) in a second one that repeated part of the experiments and added the operator-cost, client-time, mask-parameter and bootstrapped-block experiments. A GPU was visible on both machines but not used: all measurements run on the CPU. `environment.json` and `pip_main.txt` / `pip_spu.txt` hold the full machine description and package versions of each session.\n')

# --- file index
pe={
 'probe_mask.jsonl':'Table 3 (masking parameter, decoding error)',
 'paper/c4_decoder.jsonl':'Table 4 (decoder error against the finest table cell)',
 'paper/c2_index.jsonl':'Index-shift check (Section 3.3; notebook 7.1)',
 'paper/tables.jsonl':'Tables 6, 7, 8, 13 (notebook 7.2)',
 'paper/c9_table9.jsonl':'Table 9',
 'paper/c9_table10.jsonl':'Table 10',
 'paper/c9_table9_chunk16.jsonl':'Table 11',
 'paper/c9_table10_chunk16.jsonl':'Table 12',
 'paper/c9_table6_d2048.jsonl':'Table 14 (d=2048)',
 'paper/c9_table6_d4096.jsonl':'Table 14 (d=4096)',
 'paper/c13_table6_mean2.jsonl':'Table 15',
 'paper/softmax_n64.jsonl':'Table 16',
 'paper/softmax_n128.jsonl':'Table 17 (softmax in one process; Section 4.5)',
 'paper/softmax_n512.jsonl':'Tables 16 and 17 (Section 4.5)',
 'paper/softmax_n1024.jsonl':'Table 17 (Section 4.5)',
 'e8_softmax.jsonl':'Table 18 (validity of the softmax output; separate series, Section 4.5)',
 'paper/c1_real.jsonl':'Table 19 (real TFHE circuits, correctness oracle)',
 'e5_stress.jsonl':'Table 20 (controlled failure study)',
 'g2/e12_stages.jsonl':'Section 4.6 (stage localisation of failures; notebook 7.11)',
 'g2/e12_widths.jsonl':'Section 4.6 (notebook 7.11)',
 'g2/e12_coarse0.jsonl':'Section 4.6 (defect for a zero coarse mask)',
 'g2/e23_fixcost.jsonl':'Section 4.6 (cost of the correction)',
 'lattice/c16_rough.jsonl':'Table 21 (lattice estimator, fast mode)',
 'lattice/c16_full.jsonl':'Table 21 (lattice estimator, full mode)',
 'paper/baseline_ckks_poly.jsonl':'Table 22',
 'paper/c5_newton.jsonl':'Table 23',
 'e1_hybrid.jsonl':'Table 24 (hybrid protocol on the baseline inputs)',
 'e1_baseline.jsonl':'Tables 22-24 (matched comparison; notebook 7.7)',
 'g2/e11_norm.jsonl':'Matched normalization comparison (Section 4.8; notebook 7.7)',
 'g2/e11_softmax.jsonl':'Table 25 (matched softmax)',
 'paper/comm_measure.jsonl':'Table 26 (Section 4.9)',
 'paper/c8_comm.jsonl':'Section 4.9 (notebook 7.6)',
 'paper/c8c_levels.jsonl':'Section 4.9 (notebook 7.6)',
 'paper/c8d.jsonl':'Section 4.9 (notebook 7.6)',
 'paper/c8e_1024.jsonl':'Section 4.9 (notebook 7.6)',
 'paper/c8e_512.jsonl':'Section 4.9 (notebook 7.6)',
 'paper/c12.jsonl':'PBS cost of normalization (notebook 7.6)',
 'paper/c5d_prod.jsonl':'Comparison with server-side scheme switching (Section 2.3 / 5; notebook 7.6)',
 'e19_opcost.jsonl':'Table 27',
 'e20_spu_client.jsonl':'Table 28',
 'e2_twoparty.jsonl':'Section 4.11 (two-party baseline; notebook 7.8)',
 'e3_network.jsonl':'Section 4.10 (limited bandwidth; notebook 7.8)',
 'e3_malicious.jsonl':'Section 3.4 (tests of the security statements; notebook 7.9)',
 'g2/e14_block.jsonl':'Table 29 (bandwidth-limited rows)',
 'e10_encrypted.jsonl':'Table 29',
 'e10_simulation.json':'Section 4.12 (plaintext simulation of the block)',
 'g2/e16_encrypted.jsonl':'Section 4.12 (sequence model, encrypted)',
 'g2/e16_simulation.json':'Section 4.12 (sequence model, plaintext simulation)',
 'g2/e18_spu_block.jsonl':'Section 4.12 (block with SPU; notebook 7.13)',
 'e4_noise.jsonl':'Section 3.4 / 3.5 (security and mask experiments; notebook 7.9)',
 'e4_lambda.jsonl':'Section 3.4 / 3.5 (notebook 7.9)',
 'e4_formation.jsonl':'Section 3.4 (notebook 7.9)',
 'e4_distinguisher.jsonl':'Section 3.4 (distinguishing rates; notebook 7.9)',
 'e4_ciphertext.jsonl':'Section 3.4 (notebook 7.9)',
 'e4_cost.jsonl':'Section 3.4 / 3.5 (notebook 7.9)',
 'e4_fix.jsonl':'Section 4.6 (notebook 7.11)',
 'g2/e13_security.jsonl':'Section 3.4 (notebook 7.9)',
 'g2/e15_mpmask.jsonl':'Section 3.5 (limit on the masking parameter, exact decoder)',
 'e24_lambda_full.jsonl':'Section 3.5 (larger lambda in the full protocol)',
 'g2/e17_malicious.jsonl':'Section 3.4 (tests of the security statements; notebook 7.9)',
 'e6_bootstrap.jsonl':'Table 30',
 'g2/e6b_bootstrap.jsonl':'Table 30 (further settings; notebook 7.8)',
 'e25_block_ckks_boot.jsonl':'Table 31',
 'e25_ckks_vs_hybrid.csv':'Table 31 (derived by a notebook cell)',
 'r13_breakeven.csv':'Section 5 (multi-layer cost model; calculated)',
 'r13_layers.csv':'Section 5 (multi-layer cost model; calculated)',
}
A('## 3. File index\n')
A('Paper elements are named by the table numbers of the current manuscript version; “Section” entries name the section that reports the result, and “notebook 7.x” names the notebook section whose job writes the file. Lines = number of lines of the file (0 for binary files; for `.jsonl` files this is the number of records). Full SHA-256 values are in `SHA256SUMS.txt`.\n')
rows=[]
allf=sorted(glob.glob(f'{R}/results/**/*',recursive=True))
for p in allf:
    if os.path.isdir(p): continue
    rel=os.path.relpath(p,f'{R}/results')
    mach,sub=rel.split('/',1)
    n=sum(1 for _ in open(p,'rb')) if sub.endswith(('.jsonl','.csv','.tsv','.txt','.json')) else 0
    el=pe.get(sub) if mach!='lattice' else pe.get('lattice/'+sub)
    if el is None and sub.startswith('e5_partial_'): el='Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time`'
    if el is None and sub.startswith('g2/e12_partial_'): el='Record written by the stage-localisation script just before the line of `g2/e12_stages.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time`'
    if el is None and sub.endswith('.mlir'): el='Compiled stress-test circuit (MLIR text), written by the circuit-inspection script (notebook 7.11)'
    if el is None:
        el={'run_status.tsv':'Job list of the machine','code_sha256.txt':'Source hashes','environment.json':'Machine description','pip_main.txt':'Package versions (main environment)','pip_spu.txt':'Package versions (SPU environment)','e10_model.npz':'Trained weights of the digit classifier','g2/e16_model.npz':'Trained weights of the sequence model','g2/e18_inputs.npz':'Inputs of the SPU block runs'}.get(sub,'Supporting output')
    rows.append([f'`{rel}`',os.path.getsize(p),n,sha(p)[:12],el])
A(tab(['File','Bytes','Lines','SHA-256 (first 12)','Paper element'],rows))

# --- job index
A('## 4. Job index and log files\n')
A('Every job is one process. The log is the standard output and error of that process; the exit code, the running time and the command are copied from `run_status.tsv`. All jobs of the two machines ended with exit code 0 (Section 2). Outputs that have no line in `run_status.tsv` are listed in Section 4.3.\n')
for m in M:
    A(f'### 4.{list(M).index(m)+1}. Jobs of `{m}` ({M[m]})\n')
    rows=[]
    for a in status[m]:
        tag,rc,sec,cmd=a[0],a[1],a[2],a[3]
        if tag in ('e7_costmodel',): continue
        lg=f'logs/{m}/{tag}.log'
        rows.append([f'`{tag}`',rc,sec,f'`{lg}`' if os.path.exists(f'{R}/{lg}') else 'none',f'`{cmd}`'])
    A(tab(['Job','Exit','Seconds','Log','Command'],rows))
A('### 4.3. Outputs without a line in `run_status.tsv`\n')
A('* `results/lattice/c16_rough.jsonl`, `c16_full.jsonl`: output of `c16_lattice_estimate.py` (fast and full mode of the lattice estimator). Notebook jobs `c16_rough` and `c16_full`.\n* `results/epyc9555/e25_block_ckks_boot.jsonl`: four records, test indices 3, 5, 6 and 7, of the block in pure CKKS with bootstrapping. Index 3 was run as job `e25_ckks_boot_3` (`logs/epyc9555/e25_ckks_boot_3.log`), indices 5, 6 and 7 in one further process (`logs/epyc9555/e25_ckks_boot_rest.log`; the copy of this log that was saved ends inside the run of sample 7, whose record, time-stamped 22:18, is complete in the result file). The notebook runs the four as separate jobs `e25_ckks_boot_<i>`.\n* `results/epyc9555/e25_ckks_vs_hybrid.csv`, `r13_breakeven.csv`, `r13_layers.csv`: derived tables written by the notebook cells that join the records of the block runs and by `r13_cost_model.py`. The cost model reads the timings from the result archive of the main server and the bootstrapping records; it was run once on the finished archive.\n* `env_check.py` prints the environment and writes no result file.\n')

# --- headline values
A('## 5. Values read from the result files\n')
A('### 5.1 Correctness oracle: elements checked\n')
A('The oracle recomputes the exact integer circuit of every TFHE call and counts the elements for which the TFHE output differs. `elements` and `bad` are summed over all records of the file that carry an oracle entry.\n')
def walk(o,acc):
    if isinstance(o,dict):
        if isinstance(o.get('oracle'),dict) and 'elements' in o['oracle']:
            acc[0]+=o['oracle']['elements']; acc[1]+=o['oracle'].get('bad',0)
        for v in o.values(): walk(v,acc)
    elif isinstance(o,list):
        for v in o: walk(v,acc)
def tally(p):
    acc=[0,0]
    for r in J(p): walk(r,acc)
    return acc
c1=[]
for m in M:
    for r in J(f'{R}/results/{m}/paper/c1_real.jsonl'): c1.append((m,r))
groups=[('Table 14, d=2048 and d=4096',['paper/c9_table6_d2048.jsonl','paper/c9_table6_d4096.jsonl']),('Table 15',['paper/c13_table6_mean2.jsonl']),('Table 9',['paper/c9_table9.jsonl']),('Table 10',['paper/c9_table10.jsonl']),('Table 11',['paper/c9_table9_chunk16.jsonl']),('Table 12',['paper/c9_table10_chunk16.jsonl'])]
rows=[];tot=[0,0]
for name,fl in groups:
    a=[0,0]
    for fn in fl:
        t=tally(f'{R}/results/epyc9575f/{fn}'); a[0]+=t[0]; a[1]+=t[1]
    rows.append([name,'epyc9575f',a[0],a[1]]); tot[0]+=a[0]; tot[1]+=a[1]
a=[sum(r['elements'] for m,r in c1),sum(r['bad'] for m,r in c1)]
for m in M:
    e=sum(r['elements'] for mm,r in c1 if mm==m); b=sum(r['bad'] for mm,r in c1 if mm==m)
    rows.append(['Table 19 (real circuits)',m,e,b])
rows.append(['Table 19 (real circuits), both machines','',a[0],a[1]]); tot[0]+=a[0]; tot[1]+=a[1]
a=[0,0]
for fn in ['paper/softmax_n128.jsonl','paper/softmax_n512.jsonl','paper/softmax_n1024.jsonl']:
    t=tally(f'{R}/results/epyc9575f/{fn}'); a[0]+=t[0]; a[1]+=t[1]
rows.append(['Table 17 (softmax, larger settings)','epyc9575f',a[0],a[1]]); tot[0]+=a[0]; tot[1]+=a[1]
rows.append(['**Sum of the rows above (further runs)**','',tot[0],tot[1]])
A(tab(['Experiment','Machine','Elements checked','Mismatches'],rows))
FURTHER=tot[0]
A(f'The sum of the rows is {FURTHER} checked elements with {tot[1]} mismatches. The Correctness-oracle paragraph of the manuscript states 5724 further checked elements with 0 mismatches for Tables 14, 15, 9, 10, 11, 12, 19 and 17; the figure 5724 is typed from the manuscript, the sum is computed from the files.\n')

A('### 5.2 Softmax\n')
A('Records of `paper/softmax_n*.jsonl` (main server) and `e8_softmax.jsonl` (both machines). `precision` is −log2 of the root mean squared absolute error, `max err` the largest absolute error, `latency` the wall-clock time of one run.\n')
rows=[]
for m in M:
    for r in J(f'{R}/results/{m}/e8_softmax.jsonl'):
        rows.append([f'e8 / {m}',r['n'],r['R'],r['seed'],r['ckks_depth'],str(r['newton_schedule']).replace(' ',''),f(r['latency_s'],1),f(r['precision_bits'],2),f"{r['max_abs_error']:.2e}",f"{r['oracle']['elements']} / {r['oracle']['bad']}"])
A(tab(['Source','n','R','seed','CKKS depth','Newton steps per round','latency (s)','precision (bits)','max err','oracle elements / mismatches'],rows))
rows=[]
for fn in ['softmax_n64','softmax_n128','softmax_n512','softmax_n1024']:
    for r in J(f'{R}/results/epyc9575f/paper/{fn}.jsonl'):
        if 'runs' in r:
            for x in r['runs']:
                rows.append([fn,r['n'],r['R'],x['seed'],f(x['latency_s'],1),f(x['precision_bits'],2),f"{x['max_abs_error']:.2e}",f"{x['oracle']['elements']} / {x['oracle']['bad']}"])
        else:
            rows.append([fn,r['n'],r['M'],'',f(r['latency_s'],1),f(r['precision_bits'],2),'',f"{r['tfhe_oracle']['elements']} / {r['tfhe_oracle']['bad']}"])
A(tab(['File (main server)','n','R','seed','latency (s)','precision (bits)','max err','oracle elements / mismatches'],rows))
A('The tables of the paper that report the latency and precision of the single runs at n = 64, 128, 512 and 1024 use the second table (`paper/softmax_n*.jsonl`). `e8_softmax.jsonl` is a separate series that stores the validity metrics of the output (Table 18); its runs are separate runs, and their latencies differ from those of the first table.\n')

A('### 5.3 Operator cost per call (`e19_opcost.jsonl`, EPYC 9555 and EPYC 9575F)\n')
rows=[]
for m in M:
    p=f'{R}/results/{m}/e19_opcost.jsonl'
    if not os.path.exists(p): continue
    for r in J(p):
        rows.append([m,r['op'],r['elements'],r['messages'],f(r['client_to_server_bytes']/1e6,1),f(r['server_to_client_bytes']/1e6,1),f(r['total_bytes']/1e6,1),f(r['client_cpu_s'],1),f(r.get('total_wall_s_including_serialisation',0),1),f(r['precision_bits'],2)])
A(tab(['Machine','Operator','Elements','Messages','Client→server (MB)','Server→client (MB)','Total (MB)','Client CPU (s)','Wall time (s)','Precision (bits)'],rows))

A('### 5.4 Two-party baseline, SPU 0.9.5 CHEETAH\n')
rows=[]
for m,fn in (('epyc9555','e20_spu_client.jsonl'),('epyc9575f','e2_twoparty.jsonl')):
    for r in J(f'{R}/results/{m}/{fn}'):
        rows.append([m,fn.split('.')[0],r['link'],r['op'],r['field'],r['elements'],f(r['online_time_s'],2),f(r['wire_bytes']/1e6,1),f(r['precision_bits'],1)])
A(tab(['Machine','File','Link','Operator','Field','Elements','Online time (s)','Wire (MB)','Precision (bits)'],rows))

A('### 5.5 Limited bandwidth (`e3_network.jsonl`, main server)\n')
rows=[]
for r in J(f'{R}/results/epyc9575f/e3_network.jsonl'):
    rows.append([r['case'],r['link'],r['n_elements'],f(r['wall_s'],1),f(r['transfer_s'],1),f(r['bytes_total']/1e6,1),f(r['precision_bits'],1)])
A(tab(['Case','Link','Elements','Wall (s)','Transfer (s)','Bytes (MB)','Precision (bits)'],rows))

A('### 5.6 CKKS bootstrapping and the block in pure CKKS\n')
rows=[]
for r in J(f'{R}/results/epyc9575f/e6_bootstrap.jsonl'):
    rows.append([r['slots'],r['scaling_bits'],str(r['level_budget']).replace(' ',''),r['depth'],r['levels_after'],f(r['bootstrap_s'],2),f(r['precision_bits'],1),f(r['peak_rss_gb'],1)])
A(tab(['Slots','Scaling bits','Level budget','Depth','Levels after','Bootstrap (s)','Precision (bits)','Peak RSS (GB)'],rows))
ck={r['test_index']:r for r in J(f'{R}/results/epyc9555/e25_block_ckks_boot.jsonl')}
hy={r['test_index']:r for r in J(f'{R}/results/epyc9555/e10_encrypted.jsonl')}
rows=[]
for i in sorted(ck):
    a=ck[i]; b=hy.get(i)
    rows.append([i,a['label'],a['pred_float'],a['pred_encrypted'],b['pred_encrypted'] if b else '',f(a['wall_s'],1),f(b['wall_s'],1) if b else '',f"{a['block_output_error_vs_float']:.2e}",f"{b['block_output_error_vs_float']:.2e}" if b else '',a['bootstraps'],f(a['peak_rss_gb'],1)])
A(tab(['Sample','Label','Float pred.','Pure CKKS pred.','Hybrid pred.','Pure CKKS wall (s)','Hybrid wall (s)','Pure CKKS block err.','Hybrid block err.','Bootstraps','Pure CKKS peak RSS (GB)'],rows))
mean=lambda v:sum(v)/len(v)
idx=sorted(set(ck)&set(hy))
A(f"Means over the {len(idx)} common samples: pure CKKS {mean([ck[i]['wall_s'] for i in idx]):.1f} s, hybrid {mean([hy[i]['wall_s'] for i in idx]):.1f} s.\n")

A('### 5.7 Encrypted block (`e10_encrypted.jsonl`, `g2/e14_block.jsonl`)\n')
rows=[]
for m in M:
    for r in J(f'{R}/results/{m}/e10_encrypted.jsonl'):
        rows.append([m,'e10',r['test_index'],r['label'],r['pred_encrypted'],f(r['wall_s'],1),f"{r['block_output_error_vs_float']:.2e}",f"{r['logit_error_vs_float']:.2e}",r['round_trips'],r['refreshes'],f"{r['bytes_total']:,}",(f(r['peak_rss_gb'],1) if r.get('peak_rss_gb') else '–')])
    for r in J(f'{R}/results/{m}/g2/e14_block.jsonl'):
        rows.append([m,'e14 '+r['link'],r['test_index'],r['label'],r['pred_encrypted'],f(r['wall_s'],1),f"{r['block_output_error_vs_float']:.2e}",f"{r['logit_error_vs_float']:.2e}",r['round_trips'],r['refreshes'],f"{r['bytes_total']:,}",(f(r['peak_rss_gb'],1) if r.get('peak_rss_gb') else '–')])
A(tab(['Machine','File','Sample','Label','Prediction','Wall (s)','Block error','Logit error','Round trips','Refreshes','Bytes','Peak RSS (GB)'],rows))

A('### 5.8 Sequence model (`g2/e16_encrypted.jsonl`)\n')
rows=[]
for r in J(f'{R}/results/epyc9575f/g2/e16_encrypted.jsonl'):
    rows.append([r['test_index'],f"{r['abs_error_vs_float']:.2e}",f(r['wall_s'],1),f(r['server_tfhe_s'],1),f(r['client_compute_s'],1),r['round_trips'],r['refreshes'],r['oracle']['elements'],r['oracle']['bad']])
A(tab(['Test series','Output error vs float','Wall (s)','Server TFHE (s)','Client (s)','Round trips','Refreshes','Oracle elements','Mismatches'],rows))
sim=json.load(open(f'{R}/results/epyc9575f/g2/e16_simulation.json'))
A(f"Plaintext simulation (`g2/e16_simulation.json`): RMSE float {sim['rmse_float']:.6f}, protocol tables {sim['rmse_protocol_simulation']:.6f}, training mean {sim['rmse_predict_train_mean']:.5f}, ridge {sim['rmse_ridge']:.5f}; {sim['n_train']} training and {sim['n_test']} test series.\n")

A('### 5.9 Decryption noise (`e4_noise.jsonl`)\n')
rows=[[r['point'],r['slots'],f"{r['sigma']:.2e}",f"{r['max_abs']:.2e}",f(r['excess_kurtosis'],2)] for r in J(f'{R}/results/epyc9575f/e4_noise.jsonl')]
A(tab(['Point','Slots','σ of the unmasked decryption noise','Largest |noise|','Excess kurtosis'],rows))

A('### 5.10 TFHE failures (`e5_stress.jsonl`, main server)\n')
rows=[]
for r in J(f'{R}/results/epyc9575f/e5_stress.jsonl'):
    rows.append([r['condition'],r['p_error_target'],f"{r['p_error_reported']:.3e}",r['pbs_per_element'],r['elements'],r['bad'],f(r['time_s'],0)])
A(tab(['Condition','p_error target','p_error reported','PBS per element','Elements','Failures','Time (s)'],rows))

A('### 5.11 Lattice estimator (`results/lattice`)\n')
rows=[]
for mode in ('rough','full'):
    d=json.load(open(f'{R}/results/lattice/c16_{mode}.jsonl'))
    for k,v in d.items():
        e=v['estimates_log2_rop']
        bs=min(min(x.values()) for x in e['bootstrap']); ks=min(min(x.values()) for x in e['keyswitch'])
        rows.append([k,mode,f(bs,1),f(ks,1)])
A(tab(['Circuit','Estimator mode','Smallest bootstrapping-key cost (log2)','Smallest key-switching-key cost (log2)'],rows))

A('### 5.12 Multi-layer cost model (`r13_*.csv`)\n')
A('The model is a calculation from measured unit costs, not a multi-layer run. The columns are exactly those written by `r13_cost_model.py`.\n')
for fn in ('r13_breakeven.csv','r13_layers.csv'):
    rd=list(csv.reader(open(f'{R}/results/epyc9555/{fn}')))
    A(f'`{fn}`\n'); A(tab(rd[0],rd[1:]))
open(f'{R}/RESULTS_AND_LOGS.md','w').write(''.join(md))
print('FURTHER',FURTHER,'chars',sum(len(x) for x in md))
