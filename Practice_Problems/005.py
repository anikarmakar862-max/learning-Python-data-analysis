# LeetCode - Easy
# https://leetcode.com/problems/select-data/submissions/2210208101/?envType=study-plan-v2&envId=introduction-to-pandas&lang=pythondata

import pandas as pd

def selectData(students: pd.DataFrame) -> pd.DataFrame:
    return students.loc[students.student_id ==101].drop(columns=["student_id"])