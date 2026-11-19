# todo: v0.02: combination table. Can be stored in other schema
# todo: v0.02: pep8
# todo: v0.02: do smth with updates fe.: one update DB/INE INSERT. Less connections to DB
# todo: v0.02: separate tactics and OHLC (can be even on other dbs)
# todo: v0.02: fix to many prints
# todo: v0.02: code clean
# todo: v0.02: fix zero-devide error in data frame (hard to reach)
# todo: v0.02: create process to delete old results and tactics
# todo: v0.02: decide witch results are valuable. Fe: every year winn, almost all months win, minimum profit etc.
# todo: v0.02: add to results string 4 additional values with times, with open and close times. It will be helpfull in
#  multitactic analysis. Which are the best and doesn't cross other tactics
# todo: v0.02: "if score_2 >= 200:" -- add this int config json
# todo: v0.02: indicators: RSI divergention price vs RSI
# todo: v0.02: functions interpretation
# todo: v0.02: anl functions check
# todo: v0.02: documentation
# todo: v0.02: test tactic signal creation (ok/not)
# todo: v0.02: indicators outside TA-LIB (fe. CHOP, other from trafing course FXMAG (aligators etc.)
# todo: v0.02: bulk update status tactics to check - in one query
# todo: v0.02: floats numbers in scores delayed queries on produced data
"""
pip install mysql-connector-python
pip install pandas
pip install numpy
plan 2022/02/03
"""
# Stock tactics v0.02dev

# libs
# import datetime
from db_works import db_connect
from datetime import datetime
import pandas as pd
import numpy as np
import pandas_ta as pta  # https://mrjbq7.github.io/ta-lib/
import json
import time
import os
import errhandler as eh
import socket
import talib as ta
import indicators as indc

# get settings from config json
def get_settings_json():
    with open("global_config.json") as json_conf:
        app_conf = (json.load(json_conf))
    print("conf file opened")
    return app_conf


# create temporary directory for downloaded files
def create_temp_dir(app_conf_tmp_dir_path_in):
    try:
        os.mkdir(app_conf_tmp_dir_path_in)
    except OSError as error:
        print(error)

# delete old files if exist in temp directory
def delete_old_files():
    try:
        for f in os.listdir(app_conf["tmp_dir_path"][0:len(app_conf["tmp_dir_path"])-1]):
            os.remove(os.path.join(app_conf["tmp_dir_path"][0:len(app_conf["tmp_dir_path"])-1], f))
        print("old files deleted")
    except OSError as error:
        print(error)

# todo:
def lock_other_workers():
    print("locking...")
    cursor.execute("LOCK TABLES " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_table_name"] + " WRITE"
                   # ", " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_groups_table_name"] + " WRITE"
                   # ", " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_binance_settings_table_name"] + " WRITE"                                                                               
                   ", " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_analyse_table_name"] + " READ;")
    print("locking done")

def unlock_other_workers():
    print("unlocking...")
    cursor.execute("UNLOCK TABLES;")
    print("unlocking done")

def register_worker():
    worker_hostname = str(socket.gethostname())
    worker_ipaddress = str(socket.gethostbyname(socket.gethostname()))
    print(worker_hostname)
    try:
        try:
            cursor.execute("INSERT into " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_workers_table_name"] + " (worker_hostname, worker_ipaddress) values ('"+worker_hostname+"', '"+worker_ipaddress+"') ; ")
            worker_id = str(cursor.lastrowid)
            print(worker_id)
            cnxn.commit()
        except:
            exit()
    except Exception as e:
        eh.errhandler_log(e)
    return worker_hostname, worker_id


# todo: lock record status in get_tactics_to_check()
def get_tactics_to_check():
    lock_other_workers()
    try:
        cursor.execute("SELECT tactic_id, a.download_settings_id, test_stake, "
                       "buy_indicator_1_name, buy_indicator_1_value, buy_indicator_1_operator "
                       ",buy_indicator_2_name, buy_indicator_2_value, buy_indicator_2_operator "
                       ",buy_indicator_3_name, buy_indicator_3_value, buy_indicator_3_operator "
                       ",buy_indicator_4_name, buy_indicator_4_value, buy_indicator_4_operator "
                       ",buy_indicator_5_name, buy_indicator_5_value, buy_indicator_5_operator "
                       ",buy_indicator_functions, yield_expected, wait_periods, stock_fee, iteration_start_uxtimestamp, stoploss, a.tactic_group_id "
                       "FROM " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_analyse_table_name"] + " a "
                       " join (SELECT download_settings_id, tactic_group_id FROM " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_table_name"] +
                       " where tactic_status_id = 0 limit 1 ) b "
                       " on a.download_settings_id = b.download_settings_id "
                       " and a.tactic_group_id = b.tactic_group_id"
                       " where tactic_status_id = 0 limit " + str(app_conf["tactics_pack_size"]) + ";")
        tactics_data = cursor.fetchall()
        update_tactics_data = tactics_data.copy()
    except Exception as e:
        eh.errhandler_log(e)

    # change records status
    for i in update_tactics_data:
        print(i[0])
        cursor.execute(
            "UPDATE " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_table_name"] +" SET tactic_status_id = 1, worker_id = " + str(worker_id) + " where tactic_id = " + str(
                i[0]) + " ")
    print("update status done")
    unlock_other_workers()
    cnxn.commit()
    return tactics_data

# download OHLC data from DWH
def get_ohlc_data():
    # iteration_start_uxtimestamp = 1577836800
    cursor.execute("SELECT * FROM " + app_conf["db_klines_schema_name"] + "." + app_conf["db_klines_anl_table_name"] + " where "
                                     "download_settings_id = '" + str(download_settings_id) + "' "
                                     "and close_time >= '" + str(iteration_start_uxtimestamp) + "' ; ")
    df = pd.DataFrame(cursor.fetchall())
    df_bak = df.copy()  # absolutly needed. Simple assignment doesn't work
    print("OHLC data ready")
    return df, df_bak

# delete or archive checked tactics data without fine result
def archive_checked_tactics_data():
    cursor.execute("DELETE a from " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_table_name"] + " a "
                    "LEFT JOIN " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_results_table_name"] + " b "
                    "on 1=1 and a.tactic_id = b.tactic_id "
                    "where 1 and b.tactic_id is null and a.tactic_status_id = 2")
    return print("Checked tactics data archived or deleted")


def get_structured_data():
    df.columns = ["open_time",
                  "open",
                  "high",
                  "low",
                  "close",
                  "volume",
                  "close_time",
                  "quote_asset_volume",
                  "number_of_trades",
                  "taker_buy_base_asset_volume",
                  "taker_buy_quote_asset_volume",
                  "ignore",
                  "market",
                  "tick_interval",
                  "data_granulation",
                  "stock_type",
                  "stock_exchange",
                  "download_settings_id",
                  "insert_timestamp",
                  "open_datetime",
                  "close_datetime"]


def get_indicators_basics():
    # verified
    # basics
    df["open_time_dt"] = pd.to_datetime(df["open_datetime"], unit='ms')
    df["open_time_yr"] = df["open_time_dt"].dt.year
    df["open_time_mnt"] = df["open_time_dt"].dt.month
    df["open_time_dy"] = df["open_time_dt"].dt.day

    df["change_val"] = df.close - df.open
    df["change_perc"] = df.close / df.open - 1
    df["amplitude_val"] = df.high - df.low
    df["amplitude_perc"] = df.high - df.low / df.open
    df["up_down"] = np.where(df["close"] - df["close"].shift(1) > 0, 1, -1)  # 1up / -1 down


def get_indicators_trend_and_changes():
    # NOT verified: it's trend change indicator/breakpoint indicator?
    # token: trend up/down 1 / -1
    # definition: in custom period sums of change are up or down.
    # you can combine it with ADX - trend strength by multiply both ie. -1 * 40
    # 1 - up-trend in x periods -1 - down-trend in x periods
    # values -1 (negative), 1 (positive)
    df["token_change_7"] = df["change_val"].rolling(7).sum()
    df["token_trend_7"] = np.where(df["token_change_7"] > 0, 1, -1)
    df["token_change_10"] = df["change_val"].rolling(10).sum()
    df["token_trend_10"] = np.where(df["token_change_10"] > 0, 1, -1)
    df["token_change_14"] = df["change_val"].rolling(14).sum() # oryginal
    df["token_trend_14"] = np.where(df["token_change_14"] > 0, 1, -1)
    df["token_change_24"] = df["change_val"].rolling(24).sum()
    df["token_trend_24"] = np.where(df["token_change_24"] > 0, 1, -1)
    df["token_change_50"] = df["change_val"].rolling(50).sum()
    df["token_trend_50"] = np.where(df["token_change_50"] > 0, 1, -1)
    df["token_change_100"] = df["change_val"].rolling(100).sum()
    df["token_trend_100"] = np.where(df["token_change_100"] > 0, 1, -1)
    df["token_change_200"] = df["change_val"].rolling(200).sum()
    df["token_trend_200"] = np.where(df["token_change_200"] > 0, 1, -1)

# AVERAGES
def get_indicators_averages(period_list):
    # verified tradingView
    # interpretation: not needed
    # SMA (Simple), WMA, EMA (Exponential)
    for i in period_list:
        df["sma_"+str(i)] = pta.sma(df["close"], length=i)
        df["wma_"+str(i)] = pta.wma(df["close"], length=i)
        df["ema_"+str(i)] = pta.ema(df["close"], length=i)

def get_indicators_averages_cross():
    # verified TradingView
    # GAME PROPOSAL: -1 - continue downtrend ; +1 - continue uptrend
    # fe: Buy when +1
    # Moving average crossing moving average
    # golden cross (1) and death cross (-1)
    df["cross_sma_50_200"] = np.where((df["sma_50"] - df["sma_200"] < 0) & (df["sma_50"].shift(1)
                                                                            - df["sma_200"].shift(1) > 0), -1, 0) +\
                             np.where((df["sma_50"] - df["sma_200"] > 0) & (df["sma_50"].shift(1)
                                                                            - df["sma_200"].shift(1) < 0), 1, 0)
    df["cross_sma_7_14"] = np.where((df["sma_7"] - df["sma_14"] < 0) & (df["sma_7"].shift(1)
                                                                        - df["sma_14"].shift(1) > 0), -1, 0) +\
                             np.where((df["sma_7"] - df["sma_14"] > 0) & (df["sma_7"].shift(1)
                                                                          - df["sma_14"].shift(1) < 0), 1, 0)
    df["cross_sma_7_21"] = np.where((df["sma_7"] - df["sma_21"] < 0) & (df["sma_7"].shift(1)
                                                                        - df["sma_21"].shift(1) > 0), -1, 0) +\
                             np.where((df["sma_7"] - df["sma_21"] > 0) & (df["sma_7"].shift(1)
                                                                          - df["sma_21"].shift(1) < 0), 1, 0)
    df["cross_sma_7_50"] = np.where((df["sma_7"] - df["sma_50"] < 0) & (df["sma_7"].shift(1)
                                                                        - df["sma_50"].shift(1) > 0), -1, 0) +\
                             np.where((df["sma_7"] - df["sma_50"] > 0) & (df["sma_7"].shift(1)
                                                                          - df["sma_50"].shift(1) < 0), 1, 0)

    # moving average crossing price 7, 14, 21, 50
    df["cross_sma_price_7"] = np.where((df["sma_7"] - df["close"] < 0) & (df["sma_7"].shift(1) - df["close"].shift(1) > 0), 1, 0) +\
                             np.where((df["sma_7"] - df["close"] > 0) & (df["sma_7"].shift(1) - df["close"].shift(1) < 0), -1, 0)
    df["cross_sma_price_14"] = np.where((df["sma_14"] - df["close"] < 0) & (df["sma_14"].shift(1) - df["close"].shift(1) > 0), 1, 0) +\
                             np.where((df["sma_14"] - df["close"] > 0) & (df["sma_14"].shift(1) - df["close"].shift(1) < 0), -1, 0)
    df["cross_sma_price_21"] = np.where((df["sma_21"] - df["close"] < 0) & (df["sma_21"].shift(1) - df["close"].shift(1) > 0), 1, 0) +\
                             np.where((df["sma_21"] - df["close"] > 0) & (df["sma_21"].shift(1) - df["close"].shift(1) < 0), -1, 0)
    # cross_sma_price_50 seems to be a good indicator in 2020 and 2021 in daily intervals. Better than 7,14,21
    df["cross_sma_price_50"] = np.where((df["sma_50"] - df["close"] < 0) & (df["sma_50"].shift(1) - df["close"].shift(1) > 0), 1, 0) +\
                             np.where((df["sma_50"] - df["close"] > 0) & (df["sma_50"].shift(1) - df["close"].shift(1) < 0), -1, 0)
    df["cross_sma_price_200"] = np.where((df["sma_200"] - df["close"] < 0) & (df["sma_200"].shift(1) - df["close"].shift(1) > 0), 1, 0) +\
                             np.where((df["sma_200"] - df["close"] > 0) & (df["sma_200"].shift(1) - df["close"].shift(1) < 0), -1, 0)

def get_indicators_averages_cross_periods():
    # todo: as def get_indicators_averages_cross(), but without 0 value. Show, where x is below y or under
    # 1-golden period ;-1 - death period
    df["cross_period_sma_50_200"] = np.where((df["sma_50"] < df["sma_200"]), -1, 1)
    df["cross_period_sma_7_14"] = np.where((df["sma_7"] < df["sma_14"]), -1, 1)
    df["cross_period_sma_7_21"] = np.where((df["sma_7"] < df["sma_21"]), -1, 1)
    df["cross_period_sma_7_50"] = np.where((df["sma_7"] < df["sma_50"]), -1, 1)

    # moving average crossing price 7, 14, 21, 50. From down
    df["cross_from_down_period_sma_price_7"] = np.where((df["sma_7"] < df["close"]), -1, 1)
    df["cross_from_down_period_sma_price_14"] = np.where((df["sma_14"] < df["close"]), -1, 1)
    df["cross_from_down_period_sma_price_21"] = np.where((df["sma_21"] < df["close"]), -1, 1)
    df["cross_from_down_period_sma_price_50"] = np.where((df["sma_50"] < df["close"]), -1, 1)
    df["cross_from_down_period_sma_price_200"] = np.where((df["sma_200"] < df["close"]), -1, 1)

    # moving average crossing price 7, 14, 21, 50. From UP
    df["cross_from_up_period_sma_price_7"] = np.where((df["sma_7"] < df["close"]), 1, -1)
    df["cross_from_up_period_sma_price_14"] = np.where((df["sma_14"] < df["close"]), 1, -1)
    df["cross_from_up_period_sma_price_21"] = np.where((df["sma_21"] < df["close"]), 1, -1)
    df["cross_from_up_period_sma_price_50"] = np.where((df["sma_50"] < df["close"]), 1, -1)
    df["cross_from_up_period_sma_price_200"] = np.where((df["sma_200"] < df["close"]), 1, -1)

# NEW INDICATORS FROM STOCK_FUNCTIONS

# MOMENTUM INDICATORS
# MOMENTUM INDICATORS
# MOMENTUM INDICATORS
################################################################################################################
# ROC:
    # there is no need to count ROC and ROCP - difference is x100 only
    # there is no need to count ROC and ROCR100 - difference is +100 only
    # ta and pta. PTA works wrong - doeasn't depends on period list
    # analyse only ROC and ROC_VOL
    # todo: (-1-1) indicator? token_roc: max-min -->1-0. Can be good for volume cur_volume/max_period_volume
# def get_indicators_momentum_roc_OLD(period_list):
#     # ROC - Rate of change : ((price/prevPrice)-1)*100
#     # info: low values means buy, high values means sell
#     # result integer f.e. -11
#     for i in period_list:
#         df["roc_"+str(i)] = ta.ROC(df["close"], timeperiod=i)


def get_indicators_momentum_roc(period_list):
    # token: checked 2025/12/29 OK
    # ROC - Rate of change : ((price/prevPrice)-1)*100
    # info: low values means buy, high values means sell
    # result integer f.e. -11
    for i in period_list:
        df["roc_"+str(i)] = indc.roc(close_np, period=i)

# token ROC_BEFORE # ROC_PREV_PERIOD
def get_indicators_momentum_token_prev_period_roc(period_list):
    # token: checked 2025/12/29 OK
    # odpowiednik close_np.shift(1)
    prev_close = np.empty_like(close_np)
    prev_close[0] = np.nan
    prev_close[1:] = close_np[:-1]
    for i in period_list:
        df["token_pp_roc_" + str(i)] = indc.roc(prev_close, period=i)

################################################################################################################
def get_indicators_momentum_rsi(period_list):
    # token: checked 2025/12/29 OK
    # RSI - Relative Strength Index
    # 100 - (100 / (1 + (avg gain / avg loss)))
    # can't insert 1 as argument - gen err
    # info: low values (0-20) - buy, high values (80-100) - sell
    # args: periods
    # result: 0-100 integer
    # works also with ta and pta (lcase or ucase (rsi/RSI)- depends od library you use)
    for i in period_list:
        df["rsi_"+str(i)] = indc.rsi(close_np, period=i)

# todo: indicators outside TA-LIB (fe. CHOP, other from trafing course FXMAG (aligators etc.)


def get_indicators_momentum_stoch():
    # token: checked 2026/01/04 OK (tradingview 14,1,3)
    #  1  = long signal
    # -1 = short signal
    # 0  = no signal
    # token:
    #  sygnał LONG → %K przecina %D od dołu, a oba są < 0.2
    #  sygnał SHORT → %K przecina %D od góry, a oba są > 0.8

    _k, _d = indc.stoch(high_np, low_np, close_np)
    _signal = indc.stoch_signal(_k, _d)

    df["stoch_k"] = _k
    df["stoch_d"] = _d
    df["stoch_k_d_cross"] = _signal

# VOLATILITY INDICATORS (zmiennosc)
# VOLATILITY INDICATORS (zmiennosc)
# VOLATILITY INDICATORS (zmiennosc)

def get_indicators_volatility_atr(period_list):
    # token: checked 2025/12/29 OK
    # ATR mierzy tylko zmienność, nie kierunek ceny
    # Wysoki ATR = rynek się rusza → sygnały momentum są wiarygodne.
    # Niski ATR = konsolidacja → większość sygnałów to szum.
    for i in period_list:
        df["atr_"+str(i)] = indc.atr(high_np, low_np, close_np, period=i)

def get_indicators_volatility_atrp(period_list):
    # token: checked 2025/12/30 OK
    # ATR ustandaryzowany 1-100. To właściwie zmiennosć do ceny
    # wg. mnie powinniśmy szukac poziomu tego wskazniuka, gdzie jesteśmy w stanie okreslić zmienność jako znaczaca
    # obecnie  w 2025 max to 6, w bessach jet jescze niżej - różne okresy należy traktować inaczej
    # nie ma co porownywac obecnej hossy do poprzedniej - tam pozim atr/p byl znacznie wyzszy
    # obecnie badać skale 1-7, mozna co pol (0.5, 1, 1.5 , 2 , 2.5
    for i in period_list:
        df["atrp_"+str(i)] = indc.atrp(high_np, low_np, close_np, period=i)

def get_indicators_volatility_bollinger_bands_cross():
    # token: checked 2026/01/02 OK
    upper, mid, lower = indc.bollinger_bands(close_np)
    bb_sig = indc.bbands_cross(close_np, upper, lower)
    df["bollinger_bands_cross"] = bb_sig

def get_indicators_volatility_keltner_channel():
    _high = high_np
    _low = low_np
    _close = close_np

    _middle, _upper, _lower = indc.keltner_channel(_high, _low, _close)

    # keltner channel stats
    df["keltner_channel_middle"] = _middle
    df["keltner_channel_upper"] = _upper
    df["keltner_channel_lower"] = _lower

    # keltner channel breakeout:
    df["keltner_channel_breakout"] = np.select(
        [
            df["close"] > df["keltner_channel_upper"],  # warunek long
            df["close"] < df["keltner_channel_lower"],  # warunek short
        ],
        [
            1,  # long breakout
            -1,  # short breakout
        ],
        default=0  # brak sygnału
    )


def get_indicators_volatility_keltner_channel_tradingview():
    # token: wersja zgodna z tradingview (20, 10, 2)
    _high = high_np
    _low = low_np
    _close = close_np

    _middle, _upper, _lower = indc.keltner_channel(_high, _low, _close, 14, 10,2)

    df["keltner_channel_tv_middle"] = _middle
    df["keltner_channel_tv_upper"] = _upper
    df["keltner_channel_tv_lower"] = _lower


def get_indicators_volatility_vwap():
    df["vwap"] = indc.vwap(high_np, low_np, close_np , volume_np)

# TREND INDICATORS
# TREND INDICATORS
# TREND INDICATORS

def get_indicators_trend_ema_20_50():
    # Long tylko gdy: EMA20 > EMA50
    # Short tylko gdy: EMA20 < EMA50
    # To usuwa 70–80% fałszywych sygnałów ROC.
    # "Podobno" 9/21 jest za szybkie → za dużo fałszywych zmian trendu.
    ema20 = indc.ema(close_np, 20)
    ema50 = indc.ema(close_np, 50)

    if ema20[-1] >= ema50[-1]:
        df["ema_20_50"] = 1
    else:
        df["ema_20_50"] = -1

def get_indicators_trend_macd():
    # token: checked 2026/01/02
    _macd_line, _signal_line, _hist = indc.macd(close_np)
    df["macd_line"] = _macd_line
    df["macd_signal_line"]  = _signal_line
    df["macd_hist"] = _hist


def get_indicators_trend_macd_histogram_reversal():
    # token: checked 2026/01/02
    # 1 → zmiana kierunku na LONG (histogram zaczyna rosnąć)
    # -1 → zmiana kierunku na SHORT (histogram zaczyna spadać)
    # 0 → brak sygnału

    _macd_line, _signal_line, _hist = indc.macd(close_np)
    _hist_sig = indc.macd_hist_signal_filtered(_hist)

    df["macd_hist_reversal"] = _hist_sig


def get_indicators_trend_ema(period_list):
    for i in period_list:
        _ema = indc.ema(close_np, i)
        df[f"ema_{i}"] = _ema

def get_indicators_trend_ema_price(period_list):
    # token: checked 2026/01/04 OK
    # ✔ Jeśli cena jest powyżej EMA200 → grasz tylko LONG
    # ✔ Jeśli cena jest poniżej EMA200 → grasz tylko SHORT
    # ✔ Jeśli cena jest blisko EMA200 → NIE grasz
    # 200 to wartosc default
    for i in period_list:
        ema = indc.ema(close_np, i)

        out = np.zeros(len(close_np), dtype=np.int8)

        for j in range(len(close_np)):
            if close_np[j] > ema[j]:
                out[j] = 1      # Long trend
            elif close_np[j] < ema[j]:
                out[j] = -1     # Short trend
            else:
                out[j] = 0      # Neutral

        df[f"ema_price_{i}"] = out

def get_indicators_trend_adx(period_list):
    # mowi Czy trend jest silny, czy słaby.
    #	brak trendu, konsolidacja
    # 0–15	brak trendu	rynek płaski, konsolidacja, mean‑reversion
    # 15–20	słaby trend	trend dopiero się formuje, dużo szumu
    # 20–25	średni trend	zaczyna być „prawdziwy” trend
    # 25–30	silny trend	można grać trendowo
    # 30–40	bardzo silny trend	trend stabilny, mało fałszywych sygnałów
    # >40	ekstremalnie silny trend	rzadkie, zwykle po dużych wybiciach
    for i in period_list:
        _adx = indc.adx(high_np, low_np, close_np, period=i)
        df[f"adx_{i}"] = _adx

def get_indicator_di_signal():
    """
    Dodaje kolumnę di_plus_minus_signal do DataFrame.
    Sygnał:
        1  -> DI+ > DI-
        -1 -> DI- > DI+
        0  -> brak przewagi
    """
    # używamy DI z adx_di() (TradingView logic)
    _, di_plus_vals, di_minus_vals = indc.adx_di(
        high_np, low_np, close_np, period=14
    )

    signal = np.zeros(len(close_np), dtype=np.int8)

    for i in range(len(close_np)):
        if di_plus_vals[i] > di_minus_vals[i]:
            signal[i] = 1
        elif di_minus_vals[i] > di_plus_vals[i]:
            signal[i] = -1
        else:
            signal[i] = 0

    df["di_plus_minus_signal"] = signal


def get_indicators_trend_supertrend():
    #     1 = trend wzrostowy
    #     -1 = trend spadkowy
    st, trend = indc.supertrend(high_np, low_np, close_np)
    df["supertrend"] = st
    df["supertrend_trend"] = trend


def get_indicators_trend_ema_20_50_200():
    #
    #     1 = trend wzrostowy
    #     -1 = trend spadkowy
    #     0 = brak sygnału
    ema_20 = indc.ema(close_np, 20)
    ema_50 = indc.ema(close_np, 50)
    ema_200 = indc.ema(close_np, 200)

    # Trend logic:
    df["ema_trend_20_50_200"] = np.select(
        [
            # trend wzrostowy: 20 > 50 > 200 AND close > ema20
            (ema_20 > ema_50) & (ema_50 > ema_200) & (close_np > ema_20),

            # trend spadkowy: 20 < 50 < 200 AND close < ema20
            (ema_20 < ema_50) & (ema_50 < ema_200) & (close_np < ema_20),
        ],
        [
            1,
            -1,
        ],
        default=0
    )



# VOLUME INDICATORS
# VOLUME INDICATORS
# VOLUME INDICATORS


def get_indicators_volume_sma():
    # 1 → wolumen potwierdza ruch
    # 0 → brak potwierdzenia
    # liczymy SMA wolumenu
    sma_vol20 = indc.sma(volume_np, 20)

    # zapisujemy do DataFrame
    df["vol_sma_20"] = sma_vol20

    # sygnał wolumenowy: 1 = volume > SMA20, 0 = brak potwierdzenia
    vol_signal = np.where(volume_np > sma_vol20, 1, 0)

    df["vol_sma_20_vs_vol"] = vol_signal

def get_indicators_volume_obv():
    df["obv"] = indc.obv(close_np, volume_np)

def get_indicators_volume_token_vol_perc(period_list):
    # certification: certified 20250216
    # period ind and 200 ind
    # jak ma sie wolumen do maksymalnego wolumenu z n okresow
    # osobny wskaznik dla 200 okresow - moze byc uniwersalny
    for i in period_list:
        df["token_vol_perc_"+str(i)] = df["volume"] / df["volume"].rolling(i).max()

    # df["token_vol_01_365"] = df["volume"] / df["volume"].rolling(365).max()
    # df["token_trend_200"] = np.where(df["token_change_200"] > 0, 1, -1)

##################################################################################################
# PRINT RESULTS

def print_results():
    print(df)

# EXPORT TO EXCEL
def export_results_to_xls():
    df.to_excel("exports/export_settings" + str(download_settings_id) + "_" + str(time.time()) + ".xlsx")

# DO TESTS
def get_test_result(test_stake_in,
                    test_indicator_buy_1_in, test_indicator_buy_value_1_in, buy_indicator_1_operator_in,
                    test_indicator_buy_2_in, test_indicator_buy_value_2_in, buy_indicator_2_operator_in,
                    test_indicator_buy_3_in, test_indicator_buy_value_3_in, buy_indicator_3_operator_in,
                    test_indicator_buy_4_in, test_indicator_buy_value_4_in, buy_indicator_4_operator_in,
                    test_indicator_buy_5_in, test_indicator_buy_value_5_in, buy_indicator_5_operator_in,
                    test_yield_expect_in, test_wait_periods_in, stock_fee_in, iteration_start_uxtimestamp_in, stoploss_in):
    test_stake = int(test_stake_in)
    test_yield_expect = test_yield_expect_in  # ie. 0.01=1%
    test_wait_periods = test_wait_periods_in  # ie. try to sell in next 6 periods (or 10)
    # test_stock_fee = -(stock_fee_in)  # must be minus. Delete this line, when app works after change

    #signal and operator from exec
    if test_indicator_buy_value_2_in is None:
        exec('df["tst_is_buy_signal"] = np.where((df[test_indicator_buy_1_in] '+ buy_indicator_1_operator_in +' test_indicator_buy_value_1_in) '
                                            ', 1, 0)')
        print("indicators: 1")
    elif test_indicator_buy_value_3_in is None:
        exec('df["tst_is_buy_signal"] = np.where((df[test_indicator_buy_1_in] '+ buy_indicator_1_operator_in +' test_indicator_buy_value_1_in) '
                                        ' & (df[test_indicator_buy_2_in] '+ buy_indicator_2_operator_in +' test_indicator_buy_value_2_in) '
                                            ', 1, 0)')
        print("indicators: 2")
    elif test_indicator_buy_value_4_in is None:
        exec('df["tst_is_buy_signal"] = np.where((df[test_indicator_buy_1_in] '+ buy_indicator_1_operator_in +' test_indicator_buy_value_1_in) '
                                        ' & (df[test_indicator_buy_2_in] '+ buy_indicator_2_operator_in +' test_indicator_buy_value_2_in) '
                                        ' & (df[test_indicator_buy_3_in] '+ buy_indicator_3_operator_in +' test_indicator_buy_value_3_in) '                                                                 
                                            ', 1, 0)')
        print("indicators: 3")
    elif test_indicator_buy_value_5_in is None:
        exec('df["tst_is_buy_signal"] = np.where((df[test_indicator_buy_1_in] '+ buy_indicator_1_operator_in +' test_indicator_buy_value_1_in) '
                                       ' & (df[test_indicator_buy_2_in] '+ buy_indicator_2_operator_in +' test_indicator_buy_value_2_in) '
                                       ' & (df[test_indicator_buy_3_in] '+ buy_indicator_3_operator_in +' test_indicator_buy_value_3_in) '             
                                       ' & (df[test_indicator_buy_4_in] '+ buy_indicator_4_operator_in +' test_indicator_buy_value_4_in) '                                                                 
                                            ', 1, 0)')
        print("indicators: 4")
    elif test_indicator_buy_value_5_in is not None:
        exec('df["tst_is_buy_signal"] = np.where((df[test_indicator_buy_1_in] '+ buy_indicator_1_operator_in +' test_indicator_buy_value_1_in) '
                                       ' & (df[test_indicator_buy_2_in] '+ buy_indicator_2_operator_in +' test_indicator_buy_value_2_in) '
                                       ' & (df[test_indicator_buy_3_in] '+ buy_indicator_3_operator_in +' test_indicator_buy_value_3_in) '             
                                       ' & (df[test_indicator_buy_4_in] '+ buy_indicator_4_operator_in +' test_indicator_buy_value_4_in) '            
                                       ' & (df[test_indicator_buy_5_in] '+ buy_indicator_4_operator_in +' test_indicator_buy_value_5_in) '            
                                            ', 1, 0)')
        print("indicators: 5")
    #print(a)
    #exec(a)


    df["tst_sell_takeprofit_price"] = df["close"] * test_yield_expect + df["close"] # OK, 2025/12/06 CHECKED XLSX
    df["tst_sell_stoploss_price"]   = df["close"] * stoploss_in + df["close"]
    df["tst_high_in_sell_period"]   = df["high"].rolling(test_wait_periods).max().shift(-test_wait_periods) # OK, 2025/12/06 CHECKED XLSX
    df["tst_low_in_sell_period"]    = df["low"].rolling(test_wait_periods).min().shift(-test_wait_periods) # OK, 2025/12/06 CHECKED XLSX
    df["tst_sell_after_takeprofit"] = np.where(df['tst_high_in_sell_period'] >= df["tst_sell_takeprofit_price"], 1, 0) # OK, 2025/12/06 CHECKED XLSX
    df["tst_sell_after_stoploss"]   = np.where(df['tst_low_in_sell_period'] <= df["tst_sell_stoploss_price"], 1, 0)

    # old before stoploss: df["tst_sold_price"] = np.where(df['tst_sell_after_takeprofit'] == 1, df["tst_sell_price"], df["close"].shift(-1 * test_wait_periods)) # market after time # OK, 2025/12/06 CHECKED XLSX
    df["tst_sold_price"] = np.where(
        df["tst_sell_after_stoploss"] == 1,
        df["tst_sell_stoploss_price"],
        np.where(
            df["tst_sell_after_takeprofit"] == 1,
            df["tst_sell_takeprofit_price"],
            df["close"].shift(-1 * test_wait_periods)))
    df["tst_sold_diff_perc"]                        = df["tst_sold_price"] / df["close"] # OK, 2025/12/06 CHECKED XLSX
    df["tst_single_game_result"]                    = np.where(df['tst_sold_diff_perc'] > 1, 1, -1) # OK, 2025/12/06 CHECKED XLSX
    df["tst_buy_sell_fee"]                          = stock_fee_in  # OK, 2025/12/06 CHECKED - FEES ARE GENERATED IN TACTIC_GENERATOR. FEE is in CASH not percent. Not include stoploss!!!
    df["tst_single_game_earn"]                      = test_stake * df["tst_sold_diff_perc"] - test_stake # OK, 2025/12/06 CHECKED
    df["tst_single_game_earn_minus_fees"]           = df["tst_single_game_earn"] - df["tst_buy_sell_fee"] # OK, 2025/12/06 CHECKED, poprawa
    df["tst_single_game_earn_minus_fees_plus"]      = np.where(df["tst_single_game_earn_minus_fees"] > 0, df["tst_single_game_earn_minus_fees"], None)
    df["tst_single_game_earn_minus_fees_minus"]     = np.where(df["tst_single_game_earn_minus_fees"] < 0, df["tst_single_game_earn_minus_fees"], None)
    df["tst_single_game_earn_minus_fees_plus_sign"] = np.where(df["tst_single_game_earn_minus_fees"] > 0, 1, None)
    df["tst_single_game_earn_minus_fees_minus_sign"] = np.where(df["tst_single_game_earn_minus_fees"] < 0, -1, None)
    #print(df)

    # df1 aggr monthly
    # --- df1: agregacja miesięczna ---
    df1 = (
        df[df["tst_is_buy_signal"] == 1]
        .groupby(["open_time_yr", "open_time_mnt"], as_index=False)
        .agg({
            "tst_is_buy_signal": "sum",
            "tst_single_game_earn_minus_fees": "sum",
            "tst_single_game_earn_minus_fees_plus": "sum",
            "tst_single_game_earn_minus_fees_minus": "sum",
            "tst_single_game_earn_minus_fees_plus_sign": "sum",
            "tst_single_game_earn_minus_fees_minus_sign": "sum"
        })
    )

    # wymuszenie typów (teraz to są zwykłe kolumny, nie MultiIndex)
    df1["open_time_yr"] = df1["open_time_yr"].astype("int64")
    df1["open_time_mnt"] = df1["open_time_mnt"].astype("int64")

    df1["earn_sign"] = np.sign(df1["tst_single_game_earn_minus_fees"])

    # jeśli chcesz mieć MultiIndex:
    df1 = df1.set_index(["open_time_yr", "open_time_mnt"])

    # df2 aggr yearly
    df2 = (
        df1[df1["tst_is_buy_signal"] >= 1]
        .reset_index()  # ← kluczowe, bo df1 ma MultiIndex
        .groupby("open_time_yr", as_index=False)
        .agg({
            "tst_is_buy_signal": "sum",
            "tst_single_game_earn_minus_fees": "sum",
            "tst_single_game_earn_minus_fees_plus": "sum",
            "tst_single_game_earn_minus_fees_minus": "sum",
            "tst_single_game_earn_minus_fees_plus_sign": "sum",
            "tst_single_game_earn_minus_fees_minus_sign": "sum"
        })
    )

    df2["open_time_yr"] = df2["open_time_yr"].astype("int64")
    df2["earn_sign"] = np.sign(df2["tst_single_game_earn_minus_fees"])
    df2 = df2.set_index("open_time_yr")

    # df3: all time statistics
    df3 = df2[df2["tst_is_buy_signal"] >= 1].aggregate({"tst_is_buy_signal": "sum",
                   "tst_single_game_earn_minus_fees": "sum",
                   "tst_single_game_earn_minus_fees_plus": "sum",
                   "tst_single_game_earn_minus_fees_minus": "sum",
                   "tst_single_game_earn_minus_fees_plus_sign": "sum",
                   "tst_single_game_earn_minus_fees_minus_sign": "sum"
                   })
    df3['earn_sign'] = np.sign(df3["tst_single_game_earn_minus_fees"])
    # print(df3)

    # jsons with results
    result_string_1 = pd.DataFrame.to_json(df1)
    result_string_2 = pd.DataFrame.to_json(df2)
    result_string_3 = pd.DataFrame.to_json(df3)
    score_1 = df3["tst_is_buy_signal"]  # sum of buy signals:  -1 or 1 . quantity
    score_2 = df3["tst_single_game_earn_minus_fees"]  # single game earn minus fees sum. amount
    score_3 = df1["earn_sign"].sum() / df1["earn_sign"].count() if df1["earn_sign"].count() > 0 else 0  # monthly game earn percent
    score_4 = df2["earn_sign"].sum() / df2["earn_sign"].count() if df2["earn_sign"].count() > 0 else 0  # yearly game earn percent
    return result_string_1, result_string_2, result_string_3, score_1, score_2, score_3, score_4

if __name__ == "__main__":
    run_mode = 1  # 1 - run on database,  2 - result to excel for tests, else: dry run

    if run_mode == 1:
        # get configuration
        app_conf = get_settings_json()

        # create or clear temp dir
        create_temp_dir(app_conf["tmp_dir_path"])

        # connect to db
        cursor, cnxn = db_connect()

        # register worker
        worker_hostname, worker_id = register_worker()

        # downloads tactics to check
        tactics_data = get_tactics_to_check()
        # get only data for one settings_id. Don't blend settings _id in one iteration

        download_settings_id = tactics_data[0][1]
        tactic_group_id = tactics_data[0][24]
        iteration_start_uxtimestamp = tactics_data[0][22] * 1000 # Binance notation for unix tmstmp

        # print(tactics_data)
        print("select done settings done")

        # get OHLC data and create data frames
        df, df_bak = get_ohlc_data()
        # print(df)

        # create structure on tactics data
        get_structured_data()
        # print(df)

        # INDICATORS
        get_indicators_basics()

        open_np = df["open"].values.astype(np.float32)
        high_np = df["high"].values.astype(np.float32)
        low_np = df["low"].values.astype(np.float32)
        close_np = df["close"].values.astype(np.float32)
        volume_np = df["volume"].values.astype(np.float32)

        # print(tactics_data)
        # activate analytic functions from tactics set
        print(tactics_data[0][18]) # buy_indicator_functions
        eval(tactics_data[0][18]) # buy_indicator_functions

        # print current df
        # print_results()

        # REAL TEST RUN
        print("begin test")
        print(len(tactics_data))

        result_rows = [] # to insert into dwh/parquet

        df_bak = df.copy()

        for i in range(len(tactics_data)):  # in tactics_data:
            print(i)
            # print(tactics_data)
            result_string_1, result_string_2, result_string_3, score_1, score_2, score_3, score_4 = get_test_result(
                int(tactics_data[i][2]),  # test_stake
                    tactics_data[i][3],   # buy_indicator_1_name
                    tactics_data[i][4],   # buy_indicator_1_value
                    tactics_data[i][5],   # buy_indicator_1_operator
                    tactics_data[i][6],   # buy_indicator_2_name
                    tactics_data[i][7],   # buy_indicator_2_value
                    tactics_data[i][8],   # buy_indicator_2_operator
                    tactics_data[i][9],   # buy_indicator_3_name
                    tactics_data[i][10],  # buy_indicator_3_value
                    tactics_data[i][11],  # buy_indicator_3_operator
                    tactics_data[i][12],  # buy_indicator_4_name
                    tactics_data[i][13],  # buy_indicator_4_value
                    tactics_data[i][14],  # buy_indicator_4_operator
                    tactics_data[i][15],  # buy_indicator_5_name
                    tactics_data[i][16],  # buy_indicator_5_value
                    tactics_data[i][17],  # buy_indicator_5_operator

                    tactics_data[i][19],  # take profit perc
                    tactics_data[i][20],  # wait_periods
                    tactics_data[i][21],  # fee
                    tactics_data[i][22],  # ux timestamp
                    tactics_data[i][23])  # stoploss perc
                    # tactics_data[i][24])  # tactic_group_id
            # insert results if results are good enough
            # todo: read upper scripts and rewrite script listed below from 0
            print("score2:")
            print(score_2)

            if score_1 >= 0: # 0 condition always pass

                # MySQL/MairaDB
                # cursor.execute(
                #     "INSERT INTO " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_results_table_name"] +" (download_settings_id, tactic_id, result_string_1, result_string_2, result_string_3, score_1, score_2, score_3, score_4, score_5, score_6, score_7, worker_id)  values "
                #                                       "(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", (
                #         download_settings_id, str(tactics_data[i][0]), result_string_1, result_string_2, result_string_3,
                #         str(int(score_1)), str(int(score_2)), str(score_3), str(score_4), str(score_5), str(score_6), str(score_7), worker_id))
                # Parquet
                result_row = {
                    "download_settings_id": download_settings_id,
                    "tactic_id": tactics_data[i][0],  # string
                    "result_string_1": result_string_1,  # string
                    "result_string_2": result_string_2,  # string
                    "result_string_3": result_string_3,  # string
                    "score_1": int(score_1),  # int
                    "score_2": int(score_2),  # int
                    "score_3": float(score_3),  # float
                    "score_4": float(score_4),
                    "worker_id": int(worker_id),  # string / int
                    "insert_timestamp_utc": int(datetime.now().timestamp()),
                    "tactic_group_id": tactic_group_id
                }
                result_rows.append(result_row)

            print("insert done or not")
            df = df_bak.copy()  # absolutlly needed. Simple assignment doesn't work in pandas
            # print(df)
            cnxn.commit()

        # budujemy DataFrame result
        df_result = pd.DataFrame(result_rows)

        # eksport do Parquet
        # wybór kolumn do partycjonowania (jedna lub kilka)
        partition_columns = ["download_settings_id", "tactic_group_id"]  # np. ["download_settings_id", "worker_id"]

        # eksport do Parquet z partycjonowaniem
        df_result.to_parquet(
            path=app_conf["results_parquet_dir_path"] + "tactics_tests_results/",
            engine="pyarrow",
            partition_cols=partition_columns,
            index=False
        )

        update_list = df_result["tactic_id"].tolist()
        # print(update_list)

        for k in update_list:
            cursor.execute(
                "UPDATE " + app_conf["db_tactics_schema_name"] + "." + app_conf["db_tactics_table_name"] + " SET tactic_status_id = 2 where tactic_id = " + str(k) + " ")
            cnxn.commit()
        print("update status done")

        # archive_checked_tactics_data()
        cnxn.commit()


    elif run_mode == 2:
        # get configuration
        app_conf = get_settings_json()

        iteration_start_uxtimestamp = 0

        # create or clear temp dir
        create_temp_dir(app_conf["tmp_dir_path"])

        # connect to db
        cursor, cnxn = db_connect()


        # get only data for one settings_id. Don't blend settings_id in one iteration
        download_settings_id = 11

        # print(tactics_data)
        print("select done settings done")

        # get OHLC data and create data frames
        df, df_bak = get_ohlc_data()
        # print(df)

        # create structure on tactics data
        get_structured_data()
        # print(df)

        # INDICATORS
        get_indicators_basics()
    #    get_indicators_momentum_roc([7, 14])

        open_np = df["open"].values.astype(np.float32)
        high_np = df["high"].values.astype(np.float32)
        low_np = df["low"].values.astype(np.float32)
        close_np = df["close"].values.astype(np.float32)
        volume_np = df["volume"].values.astype(np.float32)

        get_indicators_volatility_vwap()

        ############################## test data listed below:
        test_yield_expect = 0.015
        test_stake = 100
        test_wait_periods = 14
        stock_fee_in = 0.200015
        stoploss_in = -0.1
        df["tst_sell_takeprofit_price"] = df["close"] * test_yield_expect + df["close"]  # OK, 2025/12/06 CHECKED XLSX
        df["tst_sell_stoploss_price"] = df["close"] * stoploss_in + df["close"]
        df["tst_high_in_sell_period"] = df["high"].rolling(test_wait_periods).max().shift(-test_wait_periods)  # OK, 2025/12/06 CHECKED XLSX
        df["tst_low_in_sell_period"] = df["low"].rolling(test_wait_periods).min().shift( -test_wait_periods)  # OK, 2025/12/06 CHECKED XLSX
        df["tst_sell_after_takeprofit"] = np.where(df['tst_high_in_sell_period'] >= df["tst_sell_takeprofit_price"], 1, 0)  # OK, 2025/12/06 CHECKED XLSX
        df["tst_sell_after_stoploss"] = np.where(df['tst_low_in_sell_period'] <= df["tst_sell_stoploss_price"], 1, 0)

        # old before stoploss: df["tst_sold_price"] = np.where(df['tst_sell_after_takeprofit'] == 1, df["tst_sell_price"], df["close"].shift(-1 * test_wait_periods)) # market after time # OK, 2025/12/06 CHECKED XLSX
        df["tst_sold_price"] = np.where(
            df["tst_sell_after_stoploss"] == 1,
            df["tst_sell_stoploss_price"],
            np.where(
                df["tst_sell_after_takeprofit"] == 1,
                df["tst_sell_takeprofit_price"],
                df["close"].shift(-1 * test_wait_periods)))
        df["tst_sold_diff_perc"] = df["tst_sold_price"] / df["close"]  # OK, 2025/12/06 CHECKED XLSX
        df["tst_single_game_result"] = np.where(df['tst_sold_diff_perc'] > 1, 1, -1)  # OK, 2025/12/06 CHECKED XLSX
        df["tst_buy_sell_fee"] = stock_fee_in  # OK, 2025/12/06 CHECKED - FEES ARE GENERATED IN TACTIC_GENERATOR. FEE is in CASH not percent. Not include stoploss!!!
        df["tst_single_game_earn"] = test_stake * df["tst_sold_diff_perc"] - test_stake  # OK, 2025/12/06 CHECKED
        df["tst_single_game_earn_minus_fees"] = df["tst_single_game_earn"] - df["tst_buy_sell_fee"]  # OK, 2025/12/06 CHECKED, poprawa
        df["tst_single_game_earn_minus_fees_plus"] = np.where(df["tst_single_game_earn_minus_fees"] > 0, df["tst_single_game_earn_minus_fees"], None)
        df["tst_single_game_earn_minus_fees_minus"] = np.where(df["tst_single_game_earn_minus_fees"] < 0, df["tst_single_game_earn_minus_fees"], None)
        df["tst_single_game_earn_minus_fees_plus_sign"] = np.where(df["tst_single_game_earn_minus_fees"] > 0, 1, None)
        df["tst_single_game_earn_minus_fees_minus_sign"] = np.where(df["tst_single_game_earn_minus_fees"] < 0, -1, None)
        # print(df)

        ######get_indicators_momentum_token_roc_before([7, 14])

    #    get_indicators_momentum_roc([7, 14])
    #    get_indicators_momentum_rocp([7, 14])
    #    get_indicators_momentum_rocr([7, 14])
    #    get_indicators_momentum_rocr100([7, 14])
    #    get_indicators_volume_roc_vol([7, 14])
    #    get_indicators_volume_token_vol_01([1,2,3,4,5,6, 7, 9, 10, 12, 14, 16, 20, 21, 24, 30, 50, 100, 200])

        # export results to xlsx. Work fine, when all analytical functions needed are activated.
        export_results_to_xls()
    else:
        print("no run mode selected")