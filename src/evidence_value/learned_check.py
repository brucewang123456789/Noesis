from .core import *
from .learned_strategy import *
from .regret_learning import examples,build_pairs
from .learn_policy import execute_root
def main():
 test=examples(build_pairs(load('panel.json')['heldout']));model=RegretRoot("regret_17_weights.npz");ref=load('regret_17_heldout.json')
 for r,a in zip(test,ref):
  assert r['id']==a['id'];choices,p=model.distribution(r['p']);assert choices==r['actions']
  q=choices[int(p.argmax())];m=execute_root(r['p'],q)
  assert abs(m['utility']-a['greedy']['utility'])<1e-9 and m['wrong']==0
  # No Q3 teacher values in learned_strategy.features; exact downstream gate.
 print('LEARNED_RUNTIME_REPLAY_PASS',len(test),flush=True)
if __name__=='__main__':main()
