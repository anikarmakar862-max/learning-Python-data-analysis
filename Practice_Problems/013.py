# LeetCode - Easy
# https://leetcode.com/problems/reshape-data-concatenate/submissions/2211949567/

import pandas as pd

def concatenateTables(df1: pd.DataFrame, df2: pd.DataFrame) -> pd.DataFrame:
    return pd.concat([df1, df2])