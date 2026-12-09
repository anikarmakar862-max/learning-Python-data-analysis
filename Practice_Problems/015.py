# LeetCode - Easy
# https://leetcode.com/problems/reshape-data-melt/submissions/2213271047/?envType=problem-list-v2&envId=vltp92wh

import pandas as pd

def meltTable(report: pd.DataFrame) -> pd.DataFrame:
    melted_report = pd.melt(
        report, 
        id_vars= ["product"],
        var_name = "quarter",
        value_name = "sales"
    )
    return melted_report

# first time trying .melt() :--> id_vars- keeps the columns as it is but add rows accordingly.
#                                var_name- collapses all the other column headers into this column name
#                                value_name - the actual values
# still need lot more practice and understanding
# almost same as dataframe_name.melt() but df.melt() is easier in method chaining