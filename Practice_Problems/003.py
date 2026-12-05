# LeetCode - Easy
# https://leetcode.com/problems/get-the-size-of-a-dataframe/submissions/2210199206/?envType=study-plan-v2&envId=introduction-to-pandas&lang=pythondata

import pandas as pd

def getDataframeSize(players: pd.DataFrame) -> List[int]:
    return list(players.shape)