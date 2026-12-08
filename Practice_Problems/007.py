# LeetCode - Easy
# https://leetcode.com/problems/drop-duplicate-rows/submissions/2211915382/

import pandas as pd

def dropDuplicateEmails(customers: pd.DataFrame) -> pd.DataFrame:
    return customers.drop_duplicates(subset=["email"], keep="first")
