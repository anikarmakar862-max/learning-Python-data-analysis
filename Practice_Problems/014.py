# LeetCode - Easy
# https://leetcode.com/problems/reshape-data-pivot/submissions/2213262305/?envType=problem-list-v2&envId=vltp92wh

import pandas as pd

def pivotTable(weather: pd.DataFrame) -> pd.DataFrame:
    pivoted_weather= weather.pivot(index="month", columns="city", values="temperature")
    return pivoted_weather