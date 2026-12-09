import numpy as np

def pad_sequences(seqs: list, pad_value: int = 0, max_len: int | None = None) -> np.ndarray:
    N = len(seqs)
    L = max_len if max_len is not None else max((len(s) for s in seqs), default=0)
    out = np.full((N, L), pad_value)
    for i, s in enumerate(seqs):
        k = min(len(s), L)
        out[i, :k] = s[:k]
    return out