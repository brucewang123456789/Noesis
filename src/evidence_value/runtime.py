"""Runtime contract: a scorer proposes one legal root action; exact planning and
an independent verifier control all subsequent decisions. No teacher Q3 at inference."""
import math
import random
from .math_policy import CompactPlanner, inds
from .strategy import Session


def action_features(problem):
    """Return ordered legal query IDs (+ STOP) and the validated 14 features."""
    p = problem
    s = p.full
    solver = CompactPlanner(p)
    actions, features = [], []
    for parts, q in solver.representatives(s):
        probs = [p.mass(t) / p.mass(s) for t in parts]
        q1 = sum(a * solver.value(t, 0)[0] for a, t in zip(probs, parts)) - p.cost[q]
        q2 = sum(a * solver.value(t, 1)[0] for a, t in zip(probs, parts)) - p.cost[q]
        features.append([
            float(p.cost[q]), len(parts), float(max(probs)),
            float(-sum(float(a) * math.log2(float(a)) for a in probs)),
            float(p.stop(s)[0]), float(solver.terminal_ceiling(s)),
            float(q1), float(q2), float(q2 - q1), p.n, p.q,
            sum(float(a) for a, t in zip(probs, parts) if p.stop(t)[1][0] == "commit"),
            sum(float(a) * len(inds(t, p.n)) for a, t in zip(probs, parts)), 1.0,
        ])
        actions.append(q)
    return actions + [None], features + [[0.0] * 14]


class RootSession(Session):
    """Use a callable mapping a list of observable features to scalar logits.

    Budget is fixed to three, matching the learned protocol. A caller must execute
    query IDs externally and pass actual observations to observe(). A nomination
    is not authorization; pass it to verify_nomination with an independent verifier.
    """
    def __init__(self, problem, scorer, *, seed=None):
        super().__init__(problem, 3)
        self.scorer, self.seed, self.root_done = scorer, seed, False

    def next(self):
        if self.root_done:
            return super().next()
        actions, features = action_features(self.problem)
        scores = list(map(float, self.scorer(features)))
        if len(scores) != len(actions) or not all(math.isfinite(z) for z in scores):
            self.done = self.root_done = True
            return {"action": "defer", "reason": "INVALID_ROOT_SCORES"}
        if self.seed is None:
            index = max(range(len(scores)), key=scores.__getitem__)
        else:
            weights = [math.exp(z - max(scores)) for z in scores]
            index = random.Random(self.seed).choices(range(len(actions)), weights=weights)[0]
        self.root_done = True
        q = actions[index]
        if q is None:
            self.done = True
            _, (kind, i) = self.problem.stop(self.support)
            if kind == "commit":
                return {"action": "nominate", "candidate": i,
                        "robust_correct_lower_bound": str(self.problem.lb(self.support, i)),
                        "requires_independent_verification": True}
            return {"action": "defer", "reason": "LEARNER_STOP"}
        self.pending = q
        return {"action": "query", "query": q, "cost": str(self.problem.cost[q]),
                "proposed_by": "learned root; exact continuation"}
