import numpy as np
def norm(v): return v / v.sum()

def filtering(prior, T, S, obs):
    f = prior
    for e in obs:            # e = column index in S
        f = norm(S[:, e] * (T.T @ f))
    return f

def prediction(prior, T, S, obs, k):
    p = filtering(prior, T, S, obs)
    for _ in range(k):       # no new evidence
        p = T.T @ p
    return p
