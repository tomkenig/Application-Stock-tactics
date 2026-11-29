# 2026/11/22, checked: OK
# tactic_download_settings_id = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
tactic_group_data = {"tactic_group_name": "S46.1 ROC",
                     "tactic_group_category": "single indicator",  # multi indicators or single indicator
                     "tactic_type": "spot",  # spot, futures etc.
                     "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                     "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                     "tactic_description": "Single ROC indicator 5m +.",
                     "tactic_group_stock_tactics_version": "v0.03",
                     "download_settings_id": i,
                     "test_stake": [100],
                     "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                              "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                     "buy_indicator_1_value": [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -12, -15, -17, -20, -25,
                                               -30, -35, -40, -45, -50],
                     "buy_indicator_1_operator": ["<="],
                     "buy_indicator_2_name": ["none"],
                     "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_2_operator": ["="],
                     "buy_indicator_3_name": ["none"],
                     "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_3_operator": ["="],
                     "buy_indicator_4_name": ["none"],
                     "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_4_operator": ["="],
                     "buy_indicator_5_name": ["none"],
                     "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_5_operator": ["="],
                     "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                     # comma delimited, without list
                     "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                        0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                     "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                      50, 60, 70, 80, 90, 100, 150, 200],
                     "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                     "standard_fee": [0.001],
                     "iteration_start_uxtimestamp": 1577836800,  # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                     # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                     "paired_groups": ""
                     # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                     # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                     }

# 2026/11/22, checked: OK
# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S46.2 ROC",
                     "tactic_group_category": "single indicator",  # multi indicators or single indicator
                     "tactic_type": "spot",  # spot, futures etc.
                     "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                     "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                     "tactic_description": "Single ROC indicator 1m.",
                     "tactic_group_stock_tactics_version": "v0.03",
                     "download_settings_id": i,
                     "test_stake": [100],
                     "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                              "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                     "buy_indicator_1_value": [-0.1, -0.2, -0.33, -0.5, -0.66, -0.75, -0.8, -0.9, -1, -1.25, -1.33, -1.5, -1,66, -1,75, -2, -3, -4, -5, -6, -7, -8,-9,-10],
                     "buy_indicator_1_operator": ["<="],
                     "buy_indicator_2_name": ["none"],
                     "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_2_operator": ["="],
                     "buy_indicator_3_name": ["none"],
                     "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_3_operator": ["="],
                     "buy_indicator_4_name": ["none"],
                     "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_4_operator": ["="],
                     "buy_indicator_5_name": ["none"],
                     "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_5_operator": ["="],
                     "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                     # comma delimited, without list
                     "yield_expected": [0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,  0.01,
                                        0.0115, 0.0125, 0.0133, 0.015, 0.0166, 0.0175, 0.0175,0.0185,
                                        0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                        0.08, 0.09, 0.1],
                     "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                      50, 60, 70, 80, 90, 100, 150, 200],
                     "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                     "standard_fee": [0.001],
                     "iteration_start_uxtimestamp": 1577836800,  # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                     # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                     "paired_groups": ""
                     # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                     # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                     }




# 2026/11/22, checked: OK
# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S47 ROC",
                     "tactic_group_category": "single indicator",  # multi indicators or single indicator
                     "tactic_type": "",  # spot, futures etc.
                     "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                     "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                     "tactic_description": "Single ROC indicator 1m.",
                     "tactic_group_stock_tactics_version": "v0.03",
                     "download_settings_id": i,
                     "test_stake": [100],
                     "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                              "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                     "buy_indicator_1_value": [-0.1, -0.2, -0.33, -0.5, -0.66, -0.75, -0.8, -0.9, -1, -1.25, -1.33, -1.5, -1,66, -1,75, -2, -3, -4, -5, -6, -7, -8,-9,-10],
                     "buy_indicator_1_operator": ["<="],
                     "buy_indicator_2_name": ["none"],
                     "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_2_operator": ["="],
                     "buy_indicator_3_name": ["none"],
                     "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_3_operator": ["="],
                     "buy_indicator_4_name": ["none"],
                     "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_4_operator": ["="],
                     "buy_indicator_5_name": ["none"],
                     "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_5_operator": ["="],
                     "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                     # comma delimited, without list
                     "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                        0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                     "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                      50, 60, 70, 80, 90, 100, 150, 200],
                     "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                     "standard_fee": [0.001],
                     "iteration_start_uxtimestamp": 1577836800,  # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                     # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                     "paired_groups": ""
                     # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                     # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                     }




# 2026//11/22, checked:
# tactic_download_settings_id = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
tactic_group_data = {"tactic_group_name": "S48.1 ROC First Occ 5m plus",
                             "tactic_group_category": "multi indicators",
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Multi ROC indicator. Compare ROC to ROC before - first occurance on value. Minus ROC Values. F.e ROC change from -0.99 to -1. 5m plus intervals",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                                      "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                                      "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -12, -15, -17, -20, -25,
                                                       -30, -35, -40, -45, -50],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["token_pp_roc_1", "token_pp_roc_2", "token_pp_roc_3",
                                                      "token_pp_roc_4", "token_pp_roc_5", "token_pp_roc_6",
                                                      "token_pp_roc_7", "token_pp_roc_9", "token_pp_roc_10",
                                                      "token_pp_roc_12", "token_pp_roc_14", "token_pp_roc_16",
                                                      "token_pp_roc_20", "token_pp_roc_21", "token_pp_roc_24",
                                                      "token_pp_roc_30", "token_pp_roc_50", "token_pp_roc_100",
                                                      "token_pp_roc_200"],
                             "buy_indicator_2_value": [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10, -12, -15, -17, -20, -25,
                                                       -30, -35, -40, -45, -50],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">"],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_momentum_token_prev_period_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": [["buy_indicator_1_name", "buy_indicator_2_name"],
                                               ["buy_indicator_1_value", "buy_indicator_2_value"]]
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]] #, "" as none
                             }


# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S48.2 ROC First Occ 1m",
                             "tactic_group_category": "multi indicators",
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Multi ROC indicator. Compare ROC to ROC before - first occurance on value. Minus ROC Values. F.e ROC change from -0.99 to -1. 1m intervals",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                                      "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                                      "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [-0.1, -0.2, -0.33, -0.5, -0.66, -0.75, -0.8, -0.9, -1, -1.25, -1.33, -1.5, -1,66, -1,75, -2, -3, -4, -5, -6, -7, -8,-9,-10],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["token_pp_roc_1", "token_pp_roc_2", "token_pp_roc_3",
                                                      "token_pp_roc_4", "token_pp_roc_5", "token_pp_roc_6",
                                                      "token_pp_roc_7", "token_pp_roc_9", "token_pp_roc_10",
                                                      "token_pp_roc_12", "token_pp_roc_14", "token_pp_roc_16",
                                                      "token_pp_roc_20", "token_pp_roc_21", "token_pp_roc_24",
                                                      "token_pp_roc_30", "token_pp_roc_50", "token_pp_roc_100",
                                                      "token_pp_roc_200"],
                             "buy_indicator_2_value": [-0.1, -0.2, -0.33, -0.5, -0.66, -0.75, -0.8, -0.9, -1, -1.25, -1.33, -1.5, -1,66, -1,75, -2, -3, -4, -5, -6, -7, -8,-9,-10],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">"],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_momentum_token_prev_period_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             "yield_expected": [0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,  0.01,
                                                0.0115, 0.0125, 0.0133, 0.015, 0.0166, 0.0175, 0.0175,0.0185,
                                                0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": [["buy_indicator_1_name", "buy_indicator_2_name"],
                                               ["buy_indicator_1_value", "buy_indicator_2_value"]]
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]] #, "" as none
                             }





# 2026//11/22, checked:
# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S49 ROC First Occ 1m",
                             "tactic_group_category": "multi indicators",
                             "tactic_type": "",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Multi ROC indicator. Compare ROC to ROC before - first occurance on value. Minus ROC Values. F.e ROC change from -0.99 to -1. 1m intervals",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                                      "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                                      "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [-0.1, -0.2, -0.33, -0.5, -0.66, -0.75, -0.8, -0.9, -1, -1.25, -1.33, -1.5, -1,66, -1,75, -2, -3, -4, -5, -6, -7, -8,-9,-10],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["token_pp_roc_1", "token_pp_roc_2", "token_pp_roc_3",
                                                      "token_pp_roc_4", "token_pp_roc_5", "token_pp_roc_6",
                                                      "token_pp_roc_7", "token_pp_roc_9", "token_pp_roc_10",
                                                      "token_pp_roc_12", "token_pp_roc_14", "token_pp_roc_16",
                                                      "token_pp_roc_20", "token_pp_roc_21", "token_pp_roc_24",
                                                      "token_pp_roc_30", "token_pp_roc_50", "token_pp_roc_100",
                                                      "token_pp_roc_200"],
                             "buy_indicator_2_value": [-0.1, -0.2, -0.33, -0.5, -0.66, -0.75, -0.8, -0.9, -1, -1.25, -1.33, -1.5, -1,66, -1,75, -2, -3, -4, -5, -6, -7, -8,-9,-10],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">"],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_momentum_token_prev_period_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": [["buy_indicator_1_name", "buy_indicator_2_name"],
                                               ["buy_indicator_1_value", "buy_indicator_2_value"]]
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]] #, "" as none
                             }


################################################################################################################
################################################################################################################
################################################################################################################
################################################################################################################
################################################################################################################

# 2026//11/29, checked:

# tactic_download_settings_id = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
tactic_group_data = {"tactic_group_name": "S50.1 Golden Cross, SMA Cross",
                             "tactic_group_category": "single indicator",
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Golden Cross signal and other SMA cross buy signal",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["cross_period_sma_50_200", "cross_period_sma_7_14",
                                                      "cross_period_sma_7_21",
                                                      "cross_period_sma_7_50", "cross_from_down_period_sma_price_7",
                                                      "cross_from_down_period_sma_price_14",
                                                      "cross_from_down_period_sma_price_21",
                                                      "cross_from_down_period_sma_price_50",
                                                      "cross_from_down_period_sma_price_200",
                                                      "cross_from_up_period_sma_price_7",
                                                      "cross_from_up_period_sma_price_14",
                                                      "cross_from_up_period_sma_price_21",
                                                      "cross_from_up_period_sma_price_50",
                                                      "cross_from_up_period_sma_price_200"],
                             "buy_indicator_1_value": [1],
                             "buy_indicator_1_operator": ["=="],
                             "buy_indicator_2_name": ["none"],
                             "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["="],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_averages([7, 14, 21, 50, 200]), get_indicators_averages_cross_periods()",
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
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
                             # ["buy_indicator_1_value", "buy_indicator_2_value"]] #, "" as none
                             }

# 2026//11/29, checked:

# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S50.2 Golden Cross, SMA Cross",
                             "tactic_group_category": "single indicator",
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Golden Cross signal and other SMA cross buy signal",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["cross_period_sma_50_200", "cross_period_sma_7_14",
                                                      "cross_period_sma_7_21",
                                                      "cross_period_sma_7_50", "cross_from_down_period_sma_price_7",
                                                      "cross_from_down_period_sma_price_14",
                                                      "cross_from_down_period_sma_price_21",
                                                      "cross_from_down_period_sma_price_50",
                                                      "cross_from_down_period_sma_price_200",
                                                      "cross_from_up_period_sma_price_7",
                                                      "cross_from_up_period_sma_price_14",
                                                      "cross_from_up_period_sma_price_21",
                                                      "cross_from_up_period_sma_price_50",
                                                      "cross_from_up_period_sma_price_200"],
                             "buy_indicator_1_value": [1],
                             "buy_indicator_1_operator": ["=="],
                             "buy_indicator_2_name": ["none"],
                             "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["="],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_averages([7, 14, 21, 50, 200]), get_indicators_averages_cross_periods()",
                             "yield_expected": [0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,  0.01,
                                                0.0115, 0.0125, 0.0133, 0.015, 0.0166, 0.0175, 0.0175,0.0185,
                                                0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1],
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
                             # ["buy_indicator_1_value", "buy_indicator_2_value"]] #, "" as none
                             }



# 2026//11/29, checked:
# tactic_download_settings_id = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
tactic_group_data = {"tactic_group_name": "S51.1 Copilot, ROC plus values, ATR, EMA",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": " Momentum + Trend + Volatility (najbardziej stabilny zestaw). "
                                                   "ROC, EMA, ATR (ATRP).",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5","roc_10", "roc_14", "roc_20", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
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
# 2026//11/29, checked:
# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S51.2 Copilot, ROC plus values, ATR, EMA",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "spot",  # spot, futures etc.
                             "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": " Momentum + Trend + Volatility (najbardziej stabilny zestaw). "
                                                   "ROC, EMA, ATR (ATRP).",
                             "tactic_group_stock_tactics_version": "v0.03",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5","roc_10", "roc_14", "roc_20", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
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
                             "yield_expected": [0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,  0.01,
                                                0.0115, 0.0125, 0.0133, 0.015, 0.0166, 0.0175, 0.0175,0.0185,
                                                0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1],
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


# tactic_download_settings_id = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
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


# tactic_download_settings_id = [[1]]
tactic_group_data = {"tactic_group_name": "S52.2 Copilot, ROC minus values, ATR, EMA",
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
                             "yield_expected": [0.002, 0.003, 0.004, 0.005, 0.006, 0.007, 0.008, 0.009,  0.01,
                                                0.0115, 0.0125, 0.0133, 0.015, 0.0166, 0.0175, 0.0175,0.0185,
                                                0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1],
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






################################################################################################################
################################################################################################################
################################################################################################################
################################################################################################################
################################################################################################################
tactic_group_data = {"tactic_group_name": "ROC plus values",
                     "tactic_group_category": "single indicator",  # multi indicators or single indicator
                     "tactic_type": "",  # spot, futures etc.
                     # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                     # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                     "tactic_description": "Single ROC indicator plus values.",
                     "tactic_group_stock_tactics_version": "v0.02.20251216.2154.dev",
                     "download_settings_id": i,
                     "test_stake": [100],
                     "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                              "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                     "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25,
                                               30, 35, 40, 45, 50],
                     "buy_indicator_1_operator": [">="],
                     "buy_indicator_2_name": ["none"],
                     "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_2_operator": ["="],
                     "buy_indicator_3_name": ["none"],
                     "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_3_operator": ["="],
                     "buy_indicator_4_name": ["none"],
                     "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_4_operator": ["="],
                     "buy_indicator_5_name": ["none"],
                     "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                     "buy_indicator_5_operator": ["="],
                     "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                     # comma delimited, without list
                     "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                        0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                     "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                      50, 60, 70, 80, 90, 100, 150, 200],
                     "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                     "standard_fee": [0.001],
                     "iteration_start_uxtimestamp": 1577836800,  # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                     # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                     "paired_groups": ""
                     # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                     # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                     }






tactic_group_data = {"tactic_group_name": "ROC First plus values",
                             "tactic_group_category": "multi indicators",
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Multi ROC indicator. Compare ROC to ROC before - first occurance on value. Plus ROC Values. F.e ROC change from 0.99 to 1",
                             "tactic_group_stock_tactics_version": "v0.02.20251128.2106.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                                      "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                                      "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25,
                                                       30, 35, 40, 45, 50],
                             "buy_indicator_1_operator": [">="],
                             "buy_indicator_2_name": ["token_pp_roc_1", "token_pp_roc_2", "token_pp_roc_3",
                                                      "token_pp_roc_4", "token_pp_roc_5", "token_pp_roc_6",
                                                      "token_pp_roc_7", "token_pp_roc_9", "token_pp_roc_10",
                                                      "token_pp_roc_12", "token_pp_roc_14", "token_pp_roc_16",
                                                      "token_pp_roc_20", "token_pp_roc_21", "token_pp_roc_24",
                                                      "token_pp_roc_30", "token_pp_roc_50", "token_pp_roc_100",
                                                      "token_pp_roc_200"],
                             "buy_indicator_2_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25,
                                                       30, 35, 40, 45, 50],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["<"],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_momentum_token_prev_period_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": -1,
                             #                  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                             #                 -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                             #                 -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                                            #[-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                                            #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                                        #[-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                                        # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                                        #-0.083333, -0.1, -0.116667, -0.133333]
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": [["buy_indicator_1_name", "buy_indicator_2_name"],
                                               ["buy_indicator_1_value", "buy_indicator_2_value"]]
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]] #, "" as none
                             }



tactic_group_data = {"tactic_group_name": "RSI",
                             "tactic_group_category": "single indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Single RSI indicator.",
                             "tactic_group_stock_tactics_version": "v0.02.20251215.2224.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["rsi_2","rsi_3","rsi_4","rsi_5","rsi_6","rsi_7","rsi_9","rsi_10",
                                                      "rsi_12","rsi_14","rsi_16","rsi_20","rsi_21","rsi_24","rsi_30",
                                                      "rsi_50","rsi_100","rsi_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25, 30],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["none"],
                             "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["="],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_rsi([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             # comma delimited, without list
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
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

tactic_group_data = {"tactic_group_name": "RSI STOPLOSS 0.5",
                             "tactic_group_category": "single indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Single RSI indicator.",
                             "tactic_group_stock_tactics_version": "v0.02.20251215.2224.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["rsi_2","rsi_3","rsi_4","rsi_5","rsi_6","rsi_7","rsi_9","rsi_10",
                                                      "rsi_12","rsi_14","rsi_16","rsi_20","rsi_21","rsi_24","rsi_30",
                                                      "rsi_50","rsi_100","rsi_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25, 30],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["none"],
                             "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["="],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_rsi([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             # comma delimited, without list
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": #-1,
                                               [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                                              -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                                              -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                             # [-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                             #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                             # [-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                             # -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                             # -0.083333, -0.1, -0.116667, -0.133333]
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": [["yield_expected", "stoploss"]]
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                             }

tactic_group_data = {"tactic_group_name": "RSI STOPLOSS 0.33",
                             "tactic_group_category": "single indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Single RSI indicator.",
                             "tactic_group_stock_tactics_version": "v0.02.20251215.2224.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["rsi_2","rsi_3","rsi_4","rsi_5","rsi_6","rsi_7","rsi_9","rsi_10",
                                                      "rsi_12","rsi_14","rsi_16","rsi_20","rsi_21","rsi_24","rsi_30",
                                                      "rsi_50","rsi_100","rsi_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25, 30],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["none"],
                             "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["="],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_rsi([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             # comma delimited, without list
                             "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07,
                                                0.08, 0.09, 0.1, 0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50, 60, 70, 80, 90, 100, 150, 200],
                             "stoploss": #-1,
                                              #  [-0.005, -0.0075, -0.01, -0.0125, -0.015, -0.0175, -0.02, -0.0225, -0.025,
                                              # -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.075, -0.085, -0.1,
                                              # -0.125, -0.15, -0.175, -0.2] , # (-1) as none stoploss
                             # [-0.01, -0.015, -0.02, -0.025, -0.03, -0.035, -0.04, -0.045, -0.05, -0.06, -0.07,
                             #  -0.08, -0.09, -0.1, -0.12, -0.15, -0.17, -0.2, -0.25, -0.3, -0.35, -0.4]
                              [-0.003333, -0.005, -0.006667, -0.008333, -0.01, -0.011667, -0.013333, -0.015, -0.016667,
                              -0.02, -0.023333, -0.026667, -0.03, -0.033333, -0.04, -0.05, -0.056667, -0.066667,
                              -0.083333, -0.1, -0.116667, -0.133333],
                             "standard_fee": [0.001],
                             "iteration_start_uxtimestamp": 1577836800,
                             # 0 - no start date. Unix timestamp fe.: 1704067200 (close_date)
                             # 0 - no start date. Unix timestamp x1000 fe.: 1704067200000 (close_date)
                             "paired_groups": [["yield_expected", "stoploss"]]
                             # [["buy_indicator_1_name", "buy_indicator_2_name", "buy_indicator_3_name"],
                             # ["buy_indicator_4_value", "buy_indicator_5_value"]]
                             }



tactic_group_data = {"tactic_group_name": "Copilot, RSI + MACD + Bollinger Bands",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot, RSI + MACD + Bollinger Bands (zestaw mean reversion + trend)",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/02.2342.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["rsi_7", "rsi_14", "rsi_21"],
                             "buy_indicator_1_value": [10, 12, 14, 16, 18, 20, 21, 24, 27, 30],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["macd_hist_reversal"],
                             "buy_indicator_2_value": [-1, 0, 1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["bollinger_bands_cross"],
                             "buy_indicator_3_value": [-1, 0, 1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_rsi([7, 14, 21]), get_indicators_volatility_bollinger_bands_cross(), get_indicators_trend_macd_histogram_reversal()",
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

tactic_group_data = {"tactic_group_name": "Copilot token mod, ROC plus vals + MACD + Bollinger Bands, ver. 2",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot token mod, ROC + MACD + Bollinger Bands (MOD: RSI change "
                                                   "to ROC)",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/02.2342.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                              "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8],
                             "buy_indicator_1_operator": [">="],
                             "buy_indicator_2_name": ["macd_hist_reversal"],
                             "buy_indicator_2_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["bollinger_bands_cross"],
                             "buy_indicator_3_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_volatility_bollinger_bands_cross(), get_indicators_trend_macd_histogram_reversal()",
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

tactic_group_data = {"tactic_group_name": "Copilot token mod, ROC minus vals + MACD + Bollinger Bands",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot token mod, ROC + MACD + Bollinger Bands (MOD: RSI change "
                                                   "to ROC)",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/02.2342.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                              "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [-1, -2, -3, -4, -5, -6, -7, -8],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["macd_hist_reversal"],
                             "buy_indicator_2_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["bollinger_bands_cross"],
                             "buy_indicator_3_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_volatility_bollinger_bands_cross(), get_indicators_trend_macd_histogram_reversal()",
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

tactic_group_data = {"tactic_group_name": "Copilot, RSI + MACD + Bollinger Bands ver 2.",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot, RSI + MACD + Bollinger Bands "
                                                   "(zestaw mean reversion + trend)  ver 2.",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/02.2342.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["rsi_5","rsi_6","rsi_7","rsi_9","rsi_10",
                                                      "rsi_12","rsi_14","rsi_16","rsi_20","rsi_21","rsi_24","rsi_30",
                                                      "rsi_50","rsi_100","rsi_200"],
                             "buy_indicator_1_value": [10, 12, 14, 16, 18, 20, 21, 24, 27, 30],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["macd_hist_reversal"],
                             "buy_indicator_2_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["bollinger_bands_cross"],
                             "buy_indicator_3_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_rsi([5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_volatility_bollinger_bands_cross(), get_indicators_trend_macd_histogram_reversal()",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                                0.07,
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

tactic_group_data = {"tactic_group_name": "Copilot Stochastic + EMA(200) + Volume (scalping / szybkie wejścia)",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot Stochastic + EMA(200) + Volume (scalping / "
                                                   "szybkie wejścia)4"
                                                   "stoch - przeciecie k/d to sygnal, "
                                                   "ema to potwierdzenie trendu"
                                                   "sma(vol 20) potwierdza wolumen ",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/04.2146.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["stoch_k_d_cross"],
                             "buy_indicator_1_value": [1],
                             "buy_indicator_1_operator": ["=="],
                             "buy_indicator_2_name": ["ema_price_50", "ema_price_100", "ema_price_200"],
                             "buy_indicator_2_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["vol_sma_20_vs_vol"],
                             "buy_indicator_3_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_stoch(), "
                                                        "get_indicators_trend_ema_price([50,100,200]), "
                                                        "get_indicators_volume_sma()",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                                0.07,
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

tactic_group_data = {"tactic_group_name": "Copilot 4. ADX + DI+/- + ROC plus vals (trend strength + momentum)",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot 4. ADX + DI+/- + ROC plus vals (trend strength + momentum ",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/04.2146.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14","roc_21"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6],
                             "buy_indicator_1_operator": [">="],
                             "buy_indicator_2_name": ["adx_14"],
                             "buy_indicator_2_value": [15,20,25,30,35,40],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">="],
                             "buy_indicator_3_name": ["di_plus_minus_signal"],
                             "buy_indicator_3_value": [1,0,-1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([5,6, 7, 9, 10, 12, 14, 21]), "
                                                        "get_indicators_trend_adx([14]), "
                                                        "get_indicator_di_signal()",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50],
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

tactic_group_data = {"tactic_group_name": "Copilot 4. ADX + DI+/- + ROC minus vals (trend strength + momentum)",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "Copilot 4. ADX + DI+/- + ROC minus vals (trend strength + momentum ",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/04.2146.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_5", "roc_6", "roc_7",
                                              "roc_9", "roc_10", "roc_12", "roc_14","roc_21"],
                             "buy_indicator_1_value": [-1, -2, -3, -4, -5, -6],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["adx_14"],
                             "buy_indicator_2_value": [15,20,25,30,35,40],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">="],
                             "buy_indicator_3_name": ["di_plus_minus_signal"],
                             "buy_indicator_3_value": [1,0,-1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([5,6, 7, 9, 10, 12, 14, 21]), "
                                                        "get_indicators_trend_adx([14]), "
                                                        "get_indicator_di_signal()",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50],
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


tactic_group_data = {"tactic_group_name": "Copilot 5. Keltner Channels (breakeout) + ADX + EMA50",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "LONG:"
                                                    "świeca zamyka się powyżej górnego pasma Keltnera"
                                                    "ADX > 20 (trend ma siłę)"
                                                    "cena powyżej EMA50 (trend zgodny)"
                                                    "SHORT:"
                                                    "świeca zamyka się poniżej dolnego pasma"
                                                    "ADX > 20"
                                                    "cena poniżej EMA50"
                                                    "Dlaczego to działa:"
                                                    "Keltner pokazuje, że rynek wychodzi z kompresji"
                                                    "ADX mówi, że wybicie nie jest fałszywe"
                                                    "EMA50 filtruje kierunek"
                                                    "To jest najbardziej stabilna strategia na BTC/ETH 15m.",
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/05.2238.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["keltner_channel_breakout"],
                             "buy_indicator_1_value": [1],
                             "buy_indicator_1_operator": ["=="],
                             "buy_indicator_2_name": ["adx_14"],
                             "buy_indicator_2_value": [15,20,25,30,35,40],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">="],
                             "buy_indicator_3_name": ["ema_price_50", "ema_price_100", "ema_price_200"],
                             "buy_indicator_3_value": [1,0,-1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_volatility_keltner_channel(), "
                                                        "get_indicators_trend_adx([14]), "
                                                        "get_indicators_trend_ema_price([50, 100, 200])",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                                0.07,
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


tactic_group_data = {"tactic_group_name": "Copilot 5. MOD:  Keltner Channels (breakeout) single",
                         "tactic_group_category": "single indicator",  # multi indicators or single indicator
                         "tactic_type": "",  # spot, futures etc.
                         # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                         # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                         "tactic_description": "LONG: świeca zamyka się powyżej górnego pasma Keltnera" ,
                         "tactic_group_stock_tactics_version": "v0.02.2026/01/05.2238.dev",
                         "download_settings_id": i,
                         "test_stake": [100],
                         "buy_indicator_1_name": ["keltner_channel_breakout"],
                         "buy_indicator_1_value": [1],
                         "buy_indicator_1_operator": ["=="],
                         "buy_indicator_2_name": ["none"],
                         "buy_indicator_2_value": [0],  # numbers only! 0 as none!
                         "buy_indicator_2_operator": ["="],
                         "buy_indicator_3_name": ["none"],
                         "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                         "buy_indicator_3_operator": ["="],
                         "buy_indicator_4_name": ["none"],
                         "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                         "buy_indicator_4_operator": ["="],
                         "buy_indicator_5_name": ["none"],
                         "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                         "buy_indicator_5_operator": ["="],
                         "buy_indicator_functions": "get_indicators_volatility_keltner_channel()",
                         # comma delimited, without list
                         "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                        0.07,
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


########################### 2025/01/06 - waiting for insert
tactic_group_data = {"tactic_group_name": "Copilot 7. SuperTrend + EMA(50) + ROC(10) plus values",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "# Dlaczego działa z EMA50 i ROC(10)"
                                                    "EMA50 = filtr kierunku (grasz tylko zgodnie z trendem)."
                                                    "ROC(10) = potwierdza, że wybicie SuperTrendu ma momentum."
                                                    "SuperTrend = daje jasny sygnał wejścia (flip linii)."
                                                    "# Co to jest SuperTrend (w 5 zdaniach)"
                                                    "SuperTrend to wskaźnik trendu oparty na ATR, który rysuje linię nad lub pod ceną."
                                                    "Gdy linia jest pod ceną → trend wzrostowy, gdy nad ceną → trend spadkowy."
                                                    "Zmiana koloru/położenia linii = sygnał wejścia/wyjścia (bardzo czysty, zero zgadywania)."
                                                    "Parametry (10, 3) oznaczają: ATR(10) i mnożnik 3 — stabilne, mało szumu."
                                                    "SuperTrend działa świetnie jako mechaniczny sygnał trend-following." ,
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/05.2238.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                                      "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                                      "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [1, 2, 3, 4, 5, 6, 7, 8],
                             "buy_indicator_1_operator": [">="],
                             "buy_indicator_2_name": ["supertrend_trend"],
                             "buy_indicator_2_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["ema_price_50", "ema_price_100", "ema_price_200"],
                             "buy_indicator_3_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), "
                                                        "get_indicators_trend_supertrend(), "
                                                        "get_indicators_trend_ema_price([50, 100, 200])",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                                0.07, 0.08, 0.09, 0.1],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50,100,200],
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


tactic_group_data = {"tactic_group_name": "Copilot 7. SuperTrend + EMA(50) + ROC(10) minus values",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "# Dlaczego działa z EMA50 i ROC(10)"
                                                    "EMA50 = filtr kierunku (grasz tylko zgodnie z trendem)."
                                                    "ROC(10) = potwierdza, że wybicie SuperTrendu ma momentum."
                                                    "SuperTrend = daje jasny sygnał wejścia (flip linii)."
                                                    "# Co to jest SuperTrend (w 5 zdaniach)"
                                                    "SuperTrend to wskaźnik trendu oparty na ATR, który rysuje linię nad lub pod ceną."
                                                    "Gdy linia jest pod ceną → trend wzrostowy, gdy nad ceną → trend spadkowy."
                                                    "Zmiana koloru/położenia linii = sygnał wejścia/wyjścia (bardzo czysty, zero zgadywania)."
                                                    "Parametry (10, 3) oznaczają: ATR(10) i mnożnik 3 — stabilne, mało szumu."
                                                    "SuperTrend działa świetnie jako mechaniczny sygnał trend-following." ,
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/05.2238.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["roc_1", "roc_2", "roc_3", "roc_4", "roc_5", "roc_6", "roc_7",
                                                      "roc_9", "roc_10", "roc_12", "roc_14", "roc_16", "roc_20",
                                                      "roc_21", "roc_24", "roc_30", "roc_50", "roc_100", "roc_200"],
                             "buy_indicator_1_value": [-1, -2, -3, -4, -5, -6, -7, -8],
                             "buy_indicator_1_operator": ["<="],
                             "buy_indicator_2_name": ["supertrend_trend"],
                             "buy_indicator_2_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": ["=="],
                             "buy_indicator_3_name": ["ema_price_50", "ema_price_100", "ema_price_200"],
                             "buy_indicator_3_value": [1],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["=="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), "
                                                        "get_indicators_trend_supertrend(), "
                                                        "get_indicators_trend_ema_price([50, 100, 200])",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                                0.07, 0.08, 0.09, 0.1],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50,100,200],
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


tactic_group_data = {"tactic_group_name": "Copilot 8. EMA20 + EMA50 + EMA200 + ATR(14)  price action + trend + volatility.",
                             "tactic_group_category": "multi indicator",  # multi indicators or single indicator
                             "tactic_type": "",  # spot, futures etc.
                             # "data_granulation": "klines", # not needed,  DOUBLE IN settings table
                             # "market": "BTCUSDT", # not needed, DOUBLE IN settings table
                             "tactic_description": "EMA20, EMA50 i EMA200 pokazują trzy poziomy trendu: szybki, średni i długoterminowy — razem dają pełną strukturę rynku."
                                                    "EMA20 = krótkoterminowy impuls; EMA50 = kierunek trendu; EMA200 = główny trend (bull/bear)."
                                                    "ATR(14) mierzy zmienność i pozwala unikać wejść w konsolidacji (niski ATR = nie grasz)."
                                                    "Brak oscylatorów oznacza zero overfittingu — sygnały są czyste, oparte tylko na cenie i trendzie."
                                                    "Na 15m działa świetnie, bo trendy są czytelne; na 5m tylko z filtrem HTF (np. EMA20/50 z 1h)."
                                                    "Poprawna logika gry:"
                                                    "trend long: cena > EMA20 > EMA50 > EMA200"
                                                    "trend short: cena < EMA20 < EMA50 < EMA200"
                                                    "wejścia robisz dopiero po sygnale z innego wskaźnika (np. ATR, SuperTrend, Keltner, ROC)." ,
                             "tactic_group_stock_tactics_version": "v0.02.2026/01/05.2238.dev",
                             "download_settings_id": i,
                             "test_stake": [100],
                             "buy_indicator_1_name": ["ema_trend_20_50_200"],
                             "buy_indicator_1_value": [1],
                             "buy_indicator_1_operator": ["=="],
                             "buy_indicator_2_name": ["atrp_14"],
                             "buy_indicator_2_value": [1, 2, 3, 4, 5, 6, 7, 8],  # numbers only! 0 as none!
                             "buy_indicator_2_operator": [">="],
                             "buy_indicator_3_name": ["none"],
                             "buy_indicator_3_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_3_operator": ["="],
                             "buy_indicator_4_name": ["none"],
                             "buy_indicator_4_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_4_operator": ["="],
                             "buy_indicator_5_name": ["none"],
                             "buy_indicator_5_value": [0],  # numbers only! 0 as none!
                             "buy_indicator_5_operator": ["="],
                             "buy_indicator_functions": "get_indicators_trend_ema_20_50_200(), "
                                                        "get_indicators_volatility_atrp([14]) ",
                             # comma delimited, without list
                             "yield_expected": [0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06,
                                                0.07, 0.08, 0.09, 0.1],
                             "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40,
                                              50,100,200],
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


















