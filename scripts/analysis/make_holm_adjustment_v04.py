#!/usr/bin/env python3
"""Reproduce Holm-adjusted p values for the six frozen aggregate Fisher tests."""
from __future__ import annotations

RAW = [0.348, 0.021, 0.095, 0.013, 0.271, 0.079]

def holm_adjust(p_values: list[float]) -> list[float]:
    m = len(p_values)
    order = sorted(range(m), key=p_values.__getitem__)
    adjusted_sorted = []
    running = 0.0
    for rank, idx in enumerate(order):
        candidate = min(1.0, (m-rank) * p_values[idx])
        running = max(running, candidate)
        adjusted_sorted.append(running)
    out = [0.0] * m
    for idx, val in zip(order, adjusted_sorted):
        out[idx] = val
    return out

if __name__ == "__main__":
    for raw, adj in zip(RAW, holm_adjust(RAW)):
        print(f"{raw:.3f},{adj:.3f}")
