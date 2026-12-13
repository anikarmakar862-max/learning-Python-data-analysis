# LeetCode - Easy
# https://leetcode.com/problems/rank-scores/submissions/2216367487/

import pandas as pd

def order_scores(scores: pd.DataFrame) -> pd.DataFrame:
    scores["rank"] = scores["score"].rank(method="dense", ascending=False)
    return scores[["score","rank"]].sort_values(by="score", ascending=False)