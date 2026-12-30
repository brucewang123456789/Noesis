"""Render Noesis' source-aligned architecture as an editable, deterministic SVG."""
from pathlib import Path
from html import escape
import argparse

W, H = 1440, 880
COL = dict(bg="#ffffff", ink="#17263b", muted="#52627a", line="#a8b6c8",
           blue="#245fab", bluelt="#edf5ff", bluebd="#9dbde6",
           teal="#087d79", teallt="#e9f8f5", tealbd="#91ccbf",
           violet="#7951a8", violetlt="#f5effb", violetbd="#c8b2df",
           red="#a54a39", redlt="#fff3ef", redbd="#e0b8ae",
           graylt="#f3f6fa", graybd="#cbd5e1")
c=COL
s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
   '<title id="title">Noesis architecture: evidence-guided post-training and independent runtime verification</title>',
   '<desc id="desc">Frozen decision tasks feed exact action values and observable features. A frozen language model with trainable LoRA learns the expected decision-regret objective. The trained root scorer selects a query or stopping action. Independent execution supplies observations; exact continuation, a risk gate and a verifier govern acceptance or deferral. Both phases share the verified Ascend infrastructure.</desc>',
   '<defs>']
for name,color in (("blue",c["blue"]),("teal",c["teal"]),("violet",c["violet"]),("gray",c["muted"]),("red",c["red"])):
    s.append(f'<marker id="arrow-{name}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L8,4 L0,8 Z" fill="{color}"/></marker>')
s.append('</defs>')

def rect(x,y,w,h,fill,stroke="none",r=12,sw=1.4):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def txt(x,y,value,size=20,weight=400,fill=None,anchor="start"):
    s.append(f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill or c["ink"]}" text-anchor="{anchor}">{escape(value)}</text>')

def box(x,y,w,h,title,detail="",kind="gray",subdetail=""):
    fill,bd={"blue":("bluelt","bluebd"),"teal":("teallt","tealbd"),"violet":("violetlt","violetbd"),"red":("redlt","redbd"),"gray":("graylt","graybd")}[kind]
    rect(x,y,w,h,c[fill],c[bd],10)
    mid=x+w/2
    if subdetail:
        txt(mid,y+24,title,19,700,anchor="middle")
        txt(mid,y+46,detail,16,400,c["muted"],"middle")
        txt(mid,y+65,subdetail,16,400,c["muted"],"middle")
    elif detail:
        txt(mid,y+h/2-3,title,19,700,anchor="middle")
        txt(mid,y+h/2+18,detail,16,400,c["muted"],"middle")
    else: txt(mid,y+h/2+6,title,19,700,anchor="middle")

def edge(points,kind="gray",dash=False,end=True):
    color=c["muted"] if kind=="gray" else c[kind]
    p=" ".join(f"{x},{y}" for x,y in points)
    extra=f' marker-end="url(#arrow-{kind})"' if end else ""
    if dash: extra+=' stroke-dasharray="6 5"'
    s.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"{extra}/>')

rect(0,0,W,H,c["bg"],r=0)
txt(32,40,"Noesis system architecture",30,700)
txt(32,66,"Decision-value learning and externally governed acceptance",18,400,c["muted"])
# Phase containers; the shared infrastructure is a separate, non-sequential layer.
rect(32,87,658,690,"#f9fbfe",c["bluebd"],16)
rect(750,87,658,690,"#f8fcfa",c["tealbd"],16)
rect(48,103,42,32,c["blue"],r=7); txt(69,125,"01",17,700,"#fff","middle")
txt(101,126,"POST-TRAINING",22,700,c["blue"])
txt(56,151,"Learn the value of legal root actions",17,400,c["muted"])
rect(766,103,42,32,c["teal"],r=7); txt(787,125,"02",17,700,"#fff","middle")
txt(819,126,"RUNTIME / HARNESS",22,700,c["teal"])
txt(774,151,"Execute evidence and verify the terminal nomination",17,400,c["muted"])

# Training blocks and pathways.
box(56,174,610,58,"Frozen decision tasks","Source-disjoint supervision · legal actions")
box(56,264,291,74,"Exact Bellman planner","Finite-budget action values Q(s,a)","blue")
box(375,264,291,74,"Observable action features","14 features per legal action","blue")
edge([(361,232),(361,248),(201,248),(201,264)],"blue")
edge([(361,248),(520,248),(520,264)],"blue")
box(375,365,291,78,"Frozen LLM + LoRA","Trainable q/v projections","violet")
edge([(520,338),(520,365)],"blue")
box(375,469,291,76,"Action distribution","Yes/No logit difference · softmax","blue")
edge([(520,443),(520,469)],"blue")
box(56,469,291,76,"Expected decision-regret","Σ π(a|s) [max Q − Q(s,a)]","violet")
edge([(201,338),(201,469)],"blue")
edge([(375,507),(347,507)],"violet")
# Training return path runs outside all boxes.
edge([(201,545),(201,587),(678,587),(678,404),(666,404)],"violet",True)
txt(340,610,"AdamW · backpropagate into LoRA only",17,700,c["violet"],"middle")
# Control arm clarification; not an extra production block.
rect(56,650,610,91,"#fff",c["graybd"],10)
txt(75,677,"Matched control",18,700)
txt(75,701,"Imitation and direct regret share the frozen backbone,",17,400,c["muted"])
txt(75,723,"inputs, initialization and optimizer schedule.",17,400,c["muted"])

# Runtime root action and exact continuation.
box(774,174,610,58,"Observed state + legal actions","Hypotheses, uncertainty, evidence costs and remaining budget")
box(774,263,610,69,"Trained root-action scorer","Frozen LLM + learned LoRA; score legal root actions","violet")
edge([(1079,232),(1079,263)],"teal")
# Learned artifact transfer through the gutter and into scorer; label above the gutter.
edge([(666,382),(707,382),(707,296),(774,296)],"violet",True)
txt(720,285,"LoRA",15,700,c["violet"],"middle")
box(774,358,610,62,"Root action selection","Acquire evidence or stop (nominate / defer)","teal")
edge([(1079,332),(1079,358)],"teal")

box(774,456,291,64,"Independent query executor","Real external observation","teal")
edge([(920,420),(920,456)],"teal")
txt(944,444,"Query",15,700,c["teal"])
box(774,545,291,64,"Belief and budget update","Posterior from observed outcome","teal")
edge([(920,520),(920,545)],"teal")
box(774,635,291,65,"Exact continuation","Next query or terminal decision","teal")
edge([(920,609),(920,635)],"teal")
# Exact continuation loops to query; route outside boxes and outside label space.
edge([(774,668),(761,668),(761,488),(774,488)],"teal")
txt(919,722,"Repeat while acquisition is optimal",15,400,c["muted"],"middle")
txt(774,750,"Observation outside the modeled hypotheses → defer",16,400,c["red"])

box(1093,456,291,64,"Risk / eligibility gate","Nominate only when admissible","teal")
edge([(1239,420),(1239,456)],"teal")
txt(1262,444,"Stop",15,700,c["teal"])
# Exact stop route around the gate's left edge.
edge([(1065,668),(1079,668),(1079,488),(1093,488)],"teal")
txt(1071,622,"Stop",15,700,c["teal"],"end")
box(1093,545,291,64,"Independent verifier","Verify the nominated candidate","teal")
edge([(1239,520),(1239,545)],"teal")
box(1093,635,138,65,"Accept","Verified","teal")
box(1245,635,139,65,"Defer","Not accepted","red")
edge([(1191,609),(1191,620),(1162,620),(1162,635)],"teal")
edge([(1287,609),(1287,620),(1314,620),(1314,635)],"red")
# Gate decline goes directly to defer, without passing through verifier.
edge([(1384,488),(1394,488),(1394,667),(1384,667)],"red")
txt(1376,536,"Ineligible",14,700,c["red"],"end")
txt(1163,722,"Pass",15,700,c["teal"],"middle")
txt(1314,722,"Fail / defer",15,700,c["red"],"middle")
# Readable foundation, deliberately not a flow stage.
rect(32,797,1376,63,"#f3f6fa",c["graybd"],12)
txt(52,822,"SHARED ASCEND INFRASTRUCTURE",16,700,c["muted"])
txt(52,844,"PyTorch + torch_npu / CANN",18,700)
txt(467,844,"Transformers + PEFT",18,700)
txt(819,844,"Pinned checkpoints · isolated runtime · SHA-256 provenance",17,700)

s.append('</svg>')
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=Path(__file__).resolve().parents[1]/"assets"/"noesis-architecture.svg")
    args=p.parse_args()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text("\n".join(s)+"\n",encoding="utf-8")
if __name__=="__main__":
    main()
