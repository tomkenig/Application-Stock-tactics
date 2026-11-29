from db_works import db_connect
import measures_and_dimensions as md
import json
import errhandler as eh


def insert_tactic_group(cursor, cnxn, app_conf, tactic_group_data, eh):
    try:
        schema = app_conf["db_tactics_schema_name"]
        table = app_conf["db_tactics_groups_table_name"]

        sql = f"""
            INSERT INTO {schema}.{table} (
                tactic_group_name,
                tactic_group_category,
                tactic_group_status_id,
                tactic_group_data,
                buy_indicator_functions,
                iteration_start_uxtimestamp
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        params = (
            tactic_group_data["tactic_group_name"],
            tactic_group_data["tactic_group_category"],
            0,
            json.dumps(tactic_group_data),
            str(tactic_group_data["buy_indicator_functions"]),
            tactic_group_data["iteration_start_uxtimestamp"]
        )

        cursor.execute(sql, params)
        cnxn.commit()

        print(f"new row inserted, record id: {cursor.lastrowid}")
        return cursor.lastrowid

    except Exception as e:
        eh.errhandler_log(e)
        return None



if __name__ == "__main__":
    # get configuration
    app_conf = md.get_settings_json()
    cursor, cnxn = db_connect()

   # tactic_download_settings_id = [[2]]
   # tactic_download_settings_id = [[15],[16]]
   # tactic_download_settings_id = [[1]]  #double brackets are needed
    tactic_download_settings_id = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]  # double brackets are needed
    for i in tactic_download_settings_id:
        tactic_group_data = {"tactic_group_name": "S52.1 Copilot, ROC minus values, ATR, EMA",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": " Momentum + Trend + Volatility (najbardziej stabilny zestaw). "
                                                   "ROC, EMA, ATR (ATRP).",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5","roc_10", "roc_14","roc_20", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10],
                             "buy_indicator_1_operator": [">="],
                             "buy_indicator_2_name": ["atrp_14"],
                             "buy_indicator_2_value": [1, 2, 3, 4, 5, 6, 7, 8],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">="],
                             "buy_indicator_3_name": ["ema_20_50"],
                             "buy_indicator_3_value": [1, -1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([5, 10, 14, 20, 50, 100, 200]), get_indicators_volatility_atrp([14]), get_indicators_trend_ema_20_50()",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                             # [-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                             #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                             # [-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                             # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                             # -0.083333, -0.1, -0.116667, -0.133333]
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": ""
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                             }

        print(json.dumps(tactic_group_data))

        # insert group data
        insert_tactic_group(cursor, cnxn, app_conf, tactic_group_data, eh)


