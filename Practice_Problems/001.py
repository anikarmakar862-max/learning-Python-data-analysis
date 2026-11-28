# My first ever practice problem on LeetCode
# I haven't studied data wrangling in pandas properly
# LeetCode - Easy
# https://leetcode.com/problems/combine-two-tables/submissions/2205152431/
import pandas as pd

def combine_two_tables(person: pd.DataFrame, address: pd.DataFrame) -> pd.DataFrame:
    joined_table = pd.merge(person, address, on='personId', how='left')
    final = joined_table[['firstName', 'lastName', 'city', 'state']]
    return final
