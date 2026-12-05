# LeetCode - Easy
# https://leetcode.com/problems/create-a-new-column/submissions/2210213883/?envType=study-plan-v2&envId=introduction-to-pandas&lang=pythondata

import pandas as pd

def createBonusColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees.loc[:, "bonus"] = employees.loc[:, "salary"] * 2
    return employees
# Why does it feel like it won't work but it does work :D