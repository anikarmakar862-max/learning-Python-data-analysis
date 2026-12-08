# LeetCode - Easy
# https://leetcode.com/problems/modify-columns/submissions/2211925729/

import pandas as pd

def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees.loc[:,"salary"] = employees.loc[:, "salary"] * 2
    return employees