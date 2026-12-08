# LeetCode - Easy
# https://leetcode.com/problems/drop-missing-data/submissions/2211924680/

import pandas as pd

def dropMissingData(students: pd.DataFrame) -> pd.DataFrame:
    return students.dropna(subset="name")
