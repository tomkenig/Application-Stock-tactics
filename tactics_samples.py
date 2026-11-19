#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"ROC",
                            "tactic_group_category":"single indicators",
                            "tactic_group_stock_tactics_version":"v0.02dev",
                            "download_settings_id":i,
                            "test_stake":[100],
                            "buy_indicator_1_name":["roc_1","roc_2","roc_3","roc_4","roc_5","roc_6","roc_7","roc_9","roc_10","roc_12","roc_14","roc_16","roc_20","roc_21","roc_24","roc_30","roc_50","roc_100","roc_200"],
                            "buy_indicator_1_value":[-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-12,-15,-17,-20,-25,-30,-35,-40,-45,-50],
                            "buy_indicator_1_operator":["<"],
                             "buy_indicator_2_name": ["none"],
                             "buy_indicator_2_value": [0],  # numbers only! 0 as none!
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
                            "buy_indicator_functions":"get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                            "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                            "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                            "standard_fee":[0.001]}

#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"RSI",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["rsi_2","rsi_3","rsi_4","rsi_5","rsi_6","rsi_7","rsi_9","rsi_10","rsi_12","rsi_14","rsi_16","rsi_20","rsi_21","rsi_24","rsi_30","rsi_50","rsi_100","rsi_200"],
                         "buy_indicator_1_value":[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25, 30],
                         "buy_indicator_1_operator":["<"],
                         "buy_indicator_functions":"get_indicators_momentum_rsi([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}

#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"ADX Below",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["adx_2","adx_3","adx_4","adx_5","adx_6","adx_7","adx_9","adx_10","adx_12","adx_14","adx_16","adx_20","adx_21","adx_24","adx_30","adx_50","adx_100","adx_200"],
                         "buy_indicator_1_value":[5, 10, 15, 20, 25, 30, 35, 40],
                         "buy_indicator_1_operator":["<"],
                         "buy_indicator_functions":"get_indicators_momentum_adx([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}



#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"ADX Above",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["adx_2","adx_3","adx_4","adx_5","adx_6","adx_7","adx_9","adx_10","adx_12","adx_14","adx_16","adx_20","adx_21","adx_24","adx_30","adx_50","adx_100","adx_200"],
                         "buy_indicator_1_value":[18, 19, 20, 21, 22, 23, 24, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
                         "buy_indicator_1_operator":[">"],
                         "buy_indicator_functions":"get_indicators_momentum_adx([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}

#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"ADXR Below",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["adxr_2","adxr_3","adxr_4","adxr_5","adxr_6","adxr_7","adxr_9","adxr_10","adxr_12","adxr_14","adxr_16","adxr_20","adxr_21","adxr_24","adxr_30","adxr_50","adxr_100","adxr_200"],
                         "buy_indicator_1_value":[5, 10, 15, 20, 25, 30, 35, 40],
                         "buy_indicator_1_operator":["<"],
                         "buy_indicator_functions":"get_indicators_momentum_adxr([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}



#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"ADXR Above",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["adxr_2","adxr_3","adxr_4","adxr_5","adxr_6","adxr_7","adxr_9","adxr_10","adxr_12","adxr_14","adxr_16","adxr_20","adxr_21","adxr_24","adxr_30","adxr_50","adxr_100","adxr_200"],
                         "buy_indicator_1_value":[18, 19, 20, 21, 22, 23, 24, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
                         "buy_indicator_1_operator":[">"],
                         "buy_indicator_functions":"get_indicators_momentum_adx([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}


#
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name": "Elder force index / Force index SMA - zero cross",
                         "tactic_group_category": "single indicators",
                         "tactic_group_stock_tactics_version": "v0.02dev",
                         "download_settings_id": i,
                         "test_stake": [100],
                         "buy_indicator_1_name": ["force_index_cross_zero", "force_index_sma_zero_cross_13"],
                         "buy_indicator_1_value": [1, -1],
                         "buy_indicator_1_operator": ["=="],
                         "buy_indicator_2_name": ["none"],
                         "buy_indicator_2_value": [0],  # numbers only! 0 as none!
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
                         "buy_indicator_functions": "get_indicators_momentum_force_idx()",
                         "yield_expected": [0.01, 0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05, 0.06, 0.07, 0.08, 0.09, 0.1,
                                            0.12, 0.15, 0.17, 0.2, 0.25, 0.3, 0.35, 0.4],
                         "wait_periods": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 17, 20, 25, 30, 35, 40, 50, 60, 70, 80,
                                          90, 100, 150, 200],
                         "standard_fee": [0.001]}



i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"mfi",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["mfi_2","mfi_3","mfi_4","mfi_5","mfi_6","mfi_7","mfi_9","mfi_10","mfi_12","mfi_14","mfi_16","mfi_20","mfi_21","mfi_24","mfi_30","mfi_50","mfi_100","mfi_200"],
                         "buy_indicator_1_value":[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 17, 20, 25, 30],
                         "buy_indicator_1_operator":["<"],
                         "buy_indicator_functions":"get_indicators_momentum_mfi([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}



i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"token_vol_perc",
                         "tactic_group_category":"single indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_1_name":["token_vol_perc_2","token_vol_perc_3","token_vol_perc_4","token_vol_perc_5","token_vol_perc_6","token_vol_perc_7",
                                                  "token_vol_perc_9","token_vol_perc_10","token_vol_perc_12","token_vol_perc_14","token_vol_perc_16","token_vol_perc_20",
                                                  "token_vol_perc_21","token_vol_perc_24","token_vol_perc_30","token_vol_perc_50","token_vol_perc_100","token_vol_perc_200"],
                         "buy_indicator_1_value":[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1],
                         "buy_indicator_1_operator":[">="],
                         "buy_indicator_functions":"get_indicators_volume_token_vol_perc([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                         "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                         "standard_fee":[0.001]}


# multiindicator example
i = [[2], [3], [4], [5], [6], [7], [8], [9], [10], [11], [12], [13]]
a = {"tactic_group_name":"ROC and RSI",
                         "tactic_group_category":"multi indicators",
                         "tactic_group_stock_tactics_version":"v0.02dev",
                         "download_settings_id":i,
                         "test_stake":[100],
                         "buy_indicator_functions": "get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), "
                                                    "get_indicators_momentum_rsi([2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                         "buy_indicator_1_name":["roc_7", "roc_12","roc_14","roc_21","roc_30","roc_50","roc_100","roc_200"],
                         "buy_indicator_1_value":[-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-12,-15,-17,-20,-25,-30,-35,-40], # numbers only! 0 as none!
                         "buy_indicator_1_operator":["<"],
                         "buy_indicator_2_name": ["rsi_7","rsi_9","rsi_14","rsi_21","rsi_50","rsi_100","rsi_200"],
                         "buy_indicator_2_value":[20, 17, 15], # numbers only! 0 as none!
                         "buy_indicator_2_operator": ["<"],
                         "buy_indicator_3_name": ["none"],
                         "buy_indicator_3_value":[0], # numbers only! 0 as none!
                         "buy_indicator_3_operator": ["="],
                         "buy_indicator_4_name": ["none"],
                         "buy_indicator_4_value":[0], # numbers only! 0 as none!
                         "buy_indicator_4_operator": ["="],
                         "buy_indicator_5_name": ["none"],
                         "buy_indicator_5_value":[0], # numbers only! 0 as none!
                         "buy_indicator_5_operator": ["="],
                         "yield_expected":[0.03, 0.04, 0.05, 0.1, 0.15, 0.17, 0.2, 0.3, 0.4],
                         "wait_periods":[1,3,5,7,9,11,13,15,17,20,25],
                         "standard_fee":[0.001]}


# multiindicator ROC FIRST occurance

{"tactic_group_name":"ROC First",
                             "tactic_group_category":"multi indicators",
                             "tactic_group_stock_tactics_version":"v0.02dev",
                             "download_settings_id":i,
                             "test_stake":[100],
                             "buy_indicator_1_name":["roc_1","roc_2","roc_3","roc_4","roc_5","roc_6","roc_7","roc_9","roc_10","roc_12","roc_14","roc_16","roc_20","roc_21","roc_24","roc_30","roc_50","roc_100","roc_200"],
                             "buy_indicator_1_value":[-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-12,-15,-17,-20,-25,-30,-35,-40,-45,-50],
                             "buy_indicator_1_operator":["<="],
                             "buy_indicator_2_name": ["token_pp_roc_1","token_pp_roc_2","token_pp_roc_3","token_pp_roc_4","token_pp_roc_5","token_pp_roc_6","token_pp_roc_7","token_pp_roc_9","token_pp_roc_10","token_pp_roc_12","token_pp_roc_14","token_pp_roc_16","token_pp_roc_20","token_pp_roc_21","token_pp_roc_24","token_pp_roc_30","token_pp_roc_50","token_pp_roc_100","token_pp_roc_200"],
                             "buy_indicator_2_value": [-1,-2,-3,-4,-5,-6,-7,-8,-9,-10,-12,-15,-17,-20,-25,-30,-35,-40,-45,-50],  # numbers only! 0 as none!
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
                             "buy_indicator_functions":"get_indicators_momentum_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200]), get_indicators_momentum_token_prev_period_roc([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])",
                             "yield_expected":[0.01,0.015,0.02,0.025,0.03,0.035,0.04,0.045,0.05,0.06,0.07,0.08,0.09,0.1,0.12,0.15,0.17,0.2,0.25,0.3,0.35,0.4],
                             "wait_periods":[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,20,25,30,35,40,50,60,70,80,90,100,150,200],
                             "standard_fee":[0.001],
                             "multi_indicator_calculation":"semi-cross" # cross or semi-cross
                             }
























