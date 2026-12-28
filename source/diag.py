import re,hashlib,subprocess,os,html,json
W='/home/claude/work';C=W+'/diagcache'
DOT_DEF='graph [fontname="Helvetica",fontsize=12,bgcolor="transparent",pad=0.15,nodesep=0.35,ranksep=0.4];node [fontname="Helvetica",fontsize=12,shape=box,style="rounded,filled",fillcolor="#e8f4fd",color="#2b6cb0",penwidth=1.2,margin="0.12,0.06"];edge [fontname="Helvetica",fontsize=11,color="#4a5568",arrowsize=0.8];'
MCFG=W+'/mermaid_cfg.json'
json.dump({"theme":"neutral","flowchart":{"htmlLabels":False},"sequence":{"mirrorActors":False,"useMaxWidth":True},"fontFamily":"Helvetica, Arial, sans-serif"},open(MCFG,'w'))
open(W+'/pp.json','w').write('{"args":["--no-sandbox"]}')
def _clean(svg):
    svg=svg[svg.index('<svg'):]
    svg=re.sub(r'<!--.*?-->','',svg,flags=re.S)
    return svg.strip()
def dot(src):
    src=src.strip()
    if not re.match(r'(di)?graph',src): src='digraph{'+src+'}'
    i=src.index('{')+1; src=src[:i]+DOT_DEF+src[i:]
    r=subprocess.run(['dot','-Tsvg'],input=src,capture_output=True,text=True)
    if r.returncode: raise RuntimeError('dot: '+r.stderr+src)
    svg=_clean(r.stdout)
    svg=re.sub(r'<svg width="([\d.]+)pt" height="([\d.]+)pt"',lambda m:f'<svg width="{float(m.group(1))*1.25:.0f}" height="{float(m.group(2))*1.25:.0f}"',svg)
    return svg
def _cls(m):
    body=m.group(2).replace('>> ','>>;');items=[x.strip() for x in body.split(';') if x.strip()]
    return 'class '+m.group(1)+'{\n'+'\n'.join('    '+x for x in items)+'\n  }'
def mermaid(src,h):
    if src.strip().startswith('classDiagram'): src=re.sub(r'class (\w+)\{([^\n{}]+)\}',_cls,src)
    fi=f'/tmp/m_{h}.mmd';fo=f'/tmp/m_{h}.svg';open(fi,'w').write(src.strip()+'\n')
    r=subprocess.run(['mmdc','-p',W+'/pp.json','-c',MCFG,'-I','m'+h,'-b','transparent','-i',fi,'-o',fo],capture_output=True,text=True)
    if r.returncode or not os.path.exists(fo): raise RuntimeError('mermaid: '+r.stderr+src)
    return _clean(open(fo).read())
def stack(src):
    rows=[];title=''
    for ln in src.strip().split('\n'):
        ln=ln.strip()
        if not ln: continue
        if ln.startswith('# '): title=ln[2:];continue
        cells=[]
        for c in ln.split('|'):
            c=c.strip();w=1
            m=re.match(r'(.*)\{(\d+)\}$',c)
            if m: c,w=m.group(1).strip(),int(m.group(2))
            cells.append(f'<div style="flex:{w}">{c}</div>')
        rows.append('<div class="sr">'+''.join(cells)+'</div>')
    return (f'<div class="stt">{title}</div>' if title else '')+'<div class="stk">'+''.join(rows)+'</div>'
HELP="def lp(cons,xl,yl,pts=(),opt=None,labels=True):\n    X,Y=np.meshgrid(np.linspace(xl[0],xl[1],500),np.linspace(yl[0],yl[1],500));ok=np.ones_like(X,bool)\n    xs=np.linspace(xl[0],xl[1],10)\n    for k,(a,b,c,op,lab) in enumerate(cons):\n        col='C%d'%k;lab=None if c==0 else lab\n        v=a*X+b*Y;ok&=(v<=c+1e-9) if op=='<=' else (v>=c-1e-9)\n        if b!=0: ax.plot(xs,(c-a*xs)/b,lw=1.3,label=lab,color=col)\n        else: ax.axvline(c/a,lw=1.3,label=lab,color=col)\n    ax.contourf(X,Y,ok.astype(float),levels=[0.5,1.5],colors=['#90cdf4'],alpha=0.45)\n    for (x,y,s) in pts: ax.plot(x,y,'o',color='#2d3748',ms=4);ax.annotate(s,(x,y),xytext=(5,4),textcoords='offset points',fontsize=8.5)\n    if opt: ax.plot(opt[0],opt[1],'*',color='#c53030',ms=13)\n    ax.set_xlim(*xl);ax.set_ylim(*yl);ax.set_xlabel('x₁');ax.set_ylabel('x₂');ax.axhline(0,color='k',lw=0.6);ax.axvline(0,color='k',lw=0.6)\n    if labels: ax.legend(frameon=False,fontsize=8,loc='upper left',bbox_to_anchor=(1.0,1.0));ax.figure.set_size_inches(6.2,3.4)\n"
def plot(src):
    code="import matplotlib\nmatplotlib.use('svg')\nimport matplotlib.pyplot as plt\nimport numpy as np\nplt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'svg.fonttype':'none'})\nfig,ax=plt.subplots(figsize=(5,3.2))\n"+HELP+src+"\nax.spines['top'].set_visible(False);ax.spines['right'].set_visible(False)\nfig.tight_layout()\nimport io;b=io.StringIO();fig.savefig(b,format='svg',transparent=True);print(b.getvalue())"
    r=subprocess.run(['python3','-c',code],capture_output=True,text=True)
    if r.returncode: raise RuntimeError('plot: '+r.stderr)
    return _clean(r.stdout)
def shot(src):
    # a picture of the real output: first line = file in shots/, second line = what it shows
    import base64
    L=[x.strip() for x in src.strip().split('\n')];b=open(W+'/shots/'+L[0],'rb').read()
    from PIL import Image;w=round(Image.open(W+'/shots/'+L[0]).width/1.5)
    return f'<img style="max-width:100%;height:auto;display:block;margin:0 auto" width="{w}" alt="{html.escape(L[1])}" src="data:image/webp;base64,{base64.b64encode(b).decode()}">'
def render(kind,src):
    h=hashlib.sha1((kind+src).encode()).hexdigest()[:10];fp=f'{C}/{h}.html'
    if os.path.exists(fp): return open(fp).read()
    out={'dot':dot,'stack':stack,'plot':plot,'shot':shot}.get(kind)
    body=mermaid(src,h) if kind=='mermaid' else out(src)
    if kind!='stack': body=re.sub(r'\bid="([^"]+)"',lambda m:f'id="{h}{m.group(1)}"',body) if kind=='dot' else body
    if kind=='dot': body=body.replace('url(#',f'url(#{h}')
    res=f'<div class="diag d-{kind}">{body}</div>'
    open(fp,'w').write(res);return res
FENCE=re.compile(r'^```(dot|mermaid|stack|plot|shot)\s*\n(.*?)^```\s*$',re.S|re.M)
def preprocess(md):
    return FENCE.sub(lambda m:'\n\n'+render(m.group(1),m.group(2)).replace('\n',' ')+'\n\n',md)
