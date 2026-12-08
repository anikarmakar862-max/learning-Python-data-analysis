# LeetCode - Easy
# https://leetcode.com/problems/change-data-type/submissions/2211942604/

import pandas as pd

def changeDatatype(students: pd.DataFrame) -> pd.DataFrame:
    students["grade"] = students["grade"].astype(int)
    return students