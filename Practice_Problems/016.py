# LeetCode - Easy
# https://leetcode.com/problems/method-chaining/submissions/2213281268/?envType=problem-list-v2&envId=vltp92wh

import pandas as pd

def findHeavyAnimals(animals: pd.DataFrame) -> pd.DataFrame:
    return animals.sort_values(by="weight", ascending=False).loc[animals["weight"] > 100, ["name"]]

# Not using [] around "name" returns a Series and not a dataframe