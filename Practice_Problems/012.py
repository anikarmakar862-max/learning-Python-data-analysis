# LeetCode - Easy
# https://leetcode.com/problems/fill-missing-data/submissions/2211942604/

import pandas as pd

def fillMissingValues(products: pd.DataFrame) -> pd.DataFrame:
    products.quantity = products.quantity.fillna(value=0)
    return products