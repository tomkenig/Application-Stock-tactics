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

def get_indicators_momentum_adx(period_list):
    # ADX Average directional movement index
    # tradingview: OK (ADX(14))
    # https://en.wikipedia.org/wiki/Average_directional_movement_index
    # The ADX does not indicate trend direction or momentum, only trend strength
    # tradingview ok (20250203)
    # interpret: below 20 indicate trend weakness, and readings above 40 indicate trend strengt
    # use only combined with other indicators
    # non 1 value as arg
    # args in books: 14
    # values: 0-100
    # goal: trend strength
    # interpret: The ADX identifies a strong trend when the ADX is over 25 and a weak trend when the ADX is below 20.
    # check values 40 and less and 20 and more instead
    # source: https://www.investopedia.com/terms/a/adx.asp
    # example: get_indicators_momentum_adx([2, 5, 8, 10, 14])

    for i in period_list:
        df["adx_"+str(i)] = ta.ADX(df["high"], df["low"], df["close"], timeperiod=i)

def get_indicators_momentum_adxr(period_list):
    # ADXR Average directional movement index rating
    # ADXR różni się od ADX tym, że ADXR jest mniej wrażliwy na krótkie, szybkie odwrócenia , ponieważ ADXR daje „płynniejsze” obliczenia.
    # ADXR został opracowany w celu kompensacji wariancji nadmiernych szczytów i dołków.
    # Oblicza się ją , dodając dwie wartości ADX (wartość bieżącą i wartość n okresów wstecz), a następnie dzieląc przez dwa .
    for i in period_list:
        df["adxr_"+str(i)] = ta.ADXR(df["high"], df["low"], df["close"], timeperiod=i)


def get_indicators_momentum_apo():
    # verification: apo_10_20 ok, other based on ta-lib not, but check them
    # name: Absolute price oscillator
    # interpretation: bearish market or bullish market
    # crossing above 0 - bullish ; crossing below 0 - berish
    # APO = Shorter Period EMA – Longer Period EMA
    # problems: talib and pt-lib calculations are not pass with pattern
    # require: EMA's
    df["apo_10_20"] = df["ema_10"] - df["ema_20"]  # standard
    df["apo_talib_10_20"] = ta.APO(df["close"], fastperiod=10, slowperiod=20, matype=0)  # standart tradingview
    df["apo_talib_12_26"] = ta.APO(df["close"], fastperiod=12, slowperiod=26, matype=0)



def get_indicators_momentum_apo_cross():
    # verification: apo_cross_10_20 ok, other based on ta-lib not, but check them
    # token
    # 1 - crossing to bullish ; 0 - crossing to bearish
    df["apo_cross_10_20"] = np.where((df["apo_10_20"] > 0) & (df["apo_10_20"].shift(1) < 0), 1,
                                     np.where((df["apo_10_20"] < 0) & (df["apo_10_20"].shift(1) > 0), -1, 0))
    df["apo_cross_talib_10_20"] = np.where((df["apo_talib_10_20"] > 0) & (df["apo_talib_10_20"].shift(1) < 0), 1,
                                     np.where((df["apo_talib_10_20"] < 0) & (df["apo_talib_10_20"].shift(1) > 0),
                                              -1, 0))
    df["apo_cross_talib_12_26"] = np.where((df["apo_talib_12_26"] > 0) & (df["apo_talib_12_26"].shift(1) < 0), 1,
                                     np.where((df["apo_talib_12_26"] < 0) & (df["apo_talib_12_26"].shift(1) > 0),
                                              -1, 0))

def get_indicators_momentum_aroon(period_list):
    # https://tradersarea.pl/aroon-indicator-wskaznik-analizy-technicznej/
    #AROON
    # verification:
    # tradingView: ok

    for i in period_list:
        df["aroondown_"+str(i)], df["aroonup_"+str(i)] = ta.AROON(df["high"], df["low"], timeperiod=i)

        #AROONOSC
        df["aroonosc_"+str(i)] = ta.AROONOSC(df["high"], df["low"], timeperiod=i)

def get_indicators_momentum_bop():
    # BOP - Balance Of Power
    # checked with tradingview
    df["bop"] = pta.bop(df["open"], df["high"], df["low"], df["close"])

    # BOP  - cross zero line
    # checked with tradingview and data
    # autor: token
    # 1- buy
    df["bop_zero_cross"] = np.where((df["bop"] > 0) & (df["bop"].shift(1) < 0), 1, 0) +\
                           np.where((df["bop"] < 0) & (df["bop"].shift(1) > 0), -1, 0)

    # todo: in future add period_list in function args, but now only 14 and 50
    # BOP - Balance Of Power smoothed
    # autor: token
    # for i in period_list:
    #     df["bop_sma_" + str(i)] = pta.sma(df["bop"], length=i)

    for i in [14, 50]:
        df["bop_sma_" + str(i)] = pta.sma(df["bop"], length=i)

        # BOP SMA - cross zero line
        df["bop_sma_zero_cross_" + str(i)] = np.where((df["bop_sma_" + str(i)] > 0) & (df["bop_sma_" + str(i)].shift(1) < 0), 1, 0) +\
                               np.where((df["bop_sma_" + str(i)] < 0) & (df["bop_sma_" + str(i)].shift(1) > 0), -1, 0)


def get_indicators_momentum_cci(period_list):
    # CCI -- tradingView.. Oversold: -80 - -300/-500 - infinity scale
    for i in period_list:
        df["cci_"+str(i)] = ta.CCI(df["high"], df["low"], df["close"], i)

def get_indicators_momentum_cmo(period_list):
    #CMO - Chande Momentum Oscillator
    # based on PTA - check all interwals (maybe broken like ROC
    for i in period_list:
        df["cmo_"+str(i)] = pta.cmo(df["close"], timeperiod=i)

def get_indicators_momentum_dx(period_list):
    # DX - Directional Movement Index
    for i in period_list:
        df["dx_"+str(i)] = ta.DX(df["high"], df["low"], df["close"], timeperiod=i)

def get_indicators_momentum_force_idx():
    # Elder Force index
    # based on PTA - check all interwals (maybe broken like ROC
    # token badamy przjscia przez zero indesku i sma tego indeksu osobno
    # przejscie z minus na plus to sygnal kupna. Przejscie z plusa na minus to sygnal sprzedazy
    # sam konstruowałem wskaznik
    # https://school.stockcharts.com/doku.php?id=technical_indicators:force_index
    # tradingView NOK, but data seems to be good - 1 buy signal on force_index_sma_zero_cross_13
    df["force_index"] = (df["close"] - df["close"].shift(1)) * df["volume"]
    df["force_index_cross_zero"] = np.where((df["force_index"] > 0) &
                                          (df["force_index"].shift(1) < 0), 1, 0) + \
                                          np.where((df["force_index"] < 0) &
                                          (df["force_index"].shift(1) > 0), -1, 0)
    df["force_index_sma_13"] = pta.sma(df["force_index"], length=13)
    df["force_index_sma_zero_cross_13"] = np.where((df["force_index_sma_13"] > 0) &
                                          (df["force_index_sma_13"].shift(1) < 0), 1, 0) + \
                                          np.where((df["force_index_sma_13"] < 0) &
                                          (df["force_index_sma_13"].shift(1) > 0), -1, 0)


def get_indicators_momentum_macd():

    # MACD
    # https://pl.wikipedia.org/wiki/MACD
    # Wskaźnik bada zbieżności i rozbieżności średnich ruchomych.
    # Jest różnicą wartości długoterminowej i krótkoterminowej średniej wykładniczej.
    # linia MACD przecina linię sygnału od dołu – jest to sygnał do zakupu i zapowiedź trendu wzrostowego.
    # linia MACD przecina linię sygnału od góry – jest to sygnał do sprzedaży i zapowiedź odwrócenia trendu.
    # 1- buy signal -1  sell signal
    # todo: -1 and 1 instant as area (not only point when cross)
    # todo: sygnał, gdy linie zmierzaja do przeciecia z wyprzedzeniem, np dynamika wskazuje ze sie przetna
    df["macd"], df["macdsignal"], df["macdhist"] = ta.MACD(df["close"], fastperiod=12, slowperiod=26, signalperiod=9)
    df["upcross_downcross_macd_signal"] = np.where((df["macd"] - df["macdsignal"] > 0) & (df["macd"].shift(1) - df["macdsignal"].shift(1) < 0), 1, 0) +\
                             np.where((df["macd"] - df["macdsignal"] < 0) & (df["macd"].shift(1) - df["macdsignal"].shift(1) > 0), -1, 0)

# todo: MACDEXT - MACD with controllable MA type
# todo: MACDFIX - Moving Average Convergence/Divergence Fix 12/26

def get_indicators_momentum_mfi(period_list):
    # MFI - Money Flow Index
    # TradingView: OK (20250210) (MFI(14))
    # same cases like RSI - below 20 buy AREA under 80 - sell area
    for i in period_list:
        df["mfi_"+str(i)] = ta.MFI(df["high"], df["low"], df["close"], df["volume"], timeperiod=i)

def get_indicators_momentum_minus_di(period_list):
    # MINUS_DI - Minus Directional Indicator
    for i in period_list:
        df["minus_di_"+str(i)] = ta.MINUS_DI(df["high"], df["low"], df["close"], timeperiod=i)

def get_indicators_momentum_minus_dm(period_list):
    # MINUS_DM - Minus Directional Movement
    for i in period_list:
        df["minus_dm_"+str(i)] = ta.MINUS_DM(df["high"], df["low"], timeperiod=i)

def get_indicators_momentum_mom(period_list):
    # MOM - Momentum
    for i in period_list:
        df["mom_"+str(i)] = ta.MOM(df["close"], timeperiod=i)

def get_indicators_momentum_plus_di(period_list):
    # MINUS_DI - Minus Directional Indicator (negative)
    for i in period_list:
        df["plus_di_"+str(i)] = ta.PLUS_DI(df["high"], df["low"], df["close"], timeperiod=i)

def get_indicators_momentum_plus_dm(period_list):
    # MINUS_DM - Minus Directional Movement (positive)
    for i in period_list:
        df["plus_dm_"+str(i)] = ta.PLUS_DM(df["high"], df["low"], timeperiod=i)

def get_indicators_momentum_ppo():
    # PPO - Percentage Price Oscillator
    df["ppo_12_26"] = ta.PPO(df["close"], fastperiod=12, slowperiod=26, matype=0)  # standart
    df["ppo_10_21"] = ta.PPO(df["close"], fastperiod=10, slowperiod=21, matype=0)  # tradingview corr



def get_indicators_momentum_rocp(period_list):
    # ROCP - Rate of change Percentage: (price-prevPrice)-1
    # dziala identycznie jak ROC bez mnożenia X100 we wzorze
    # it is no <-1;-1> indicator, because growth can reach more than 100%!
    for i in period_list:
        df["rocp_"+str(i)] = ta.ROCP(df["close"], timeperiod=i)

def get_indicators_momentum_rocr(period_list):
    # ROCR - Rate of change ratio: (price/prevPrice)
    for i in period_list:
        df["rocr_"+str(i)] = ta.ROCR(df["close"], timeperiod=i)

def get_indicators_momentum_rocr100(period_list):
    # ROCR100 - Rate of change ratio 100 scale: ROC+100
    for i in period_list:
        df["rocr100_"+str(i)] = ta.ROCR100(df["close"], timeperiod=i)

def get_indicators_volume_roc_vol(period_list):
    # ROC on volume values
    for i in period_list:
        df["rocvol_"+str(i)] = ta.ROC(df["volume"], timeperiod=i)

def get_indicators_momentum_token_roc01(period_list):
    # roc/max roc in period
    for i in period_list:
        df["roc_"+str(i)] = ta.ROC(df["close"], timeperiod=i)



################################################################################################################
def get_indicators_momentum_stoch():
    # STOCH - Stochastic
    # overbought and oversold signals.
    # above 80 indicating that an asset is overbought
    # below 20 indicating that it is oversold
    # info: https://www.investopedia.com/terms/s/stochasticoscillator.asp
    df["slowk"], df["slowd"] = ta.STOCH(df["high"], df["low"], df["close"], fastk_period=5, slowk_period=3, slowk_matype=0, slowd_period=3, slowd_matype=0)

def get_indicators_momentum_stochf():
    # STOCHF - Stochastic Fast
    df["fastk"], df["fastd"] = ta.STOCHF(df["high"], df["low"], df["close"], fastk_period=5, fastd_period=3, fastd_matype=0)

def get_indicators_momentum_stochrsi(period_list):
    # STOCHRSI - Stochastic Relative Strength Index
    for i in period_list:
        df["stochrsi_fast_k_"+str(i)], df["stochrsi_fast_d_"+str(i)] = ta.STOCHRSI(df["close"], timeperiod=i, fastk_period=5, fastd_period=3, fastd_matype=0)
################################################################################################################
def get_indicators_momentum_trix(period_list):
    # TRIX - 1-day Rate-Of-Change (ROC) of a Triple Smooth EMA
    # 30 standard time period
    for i in period_list:
        df["trix_"+str(i)] = ta.TRIX(df["close"], timeperiod=i)
################################################################################################################
def get_indicators_momentum_ultosc():
    # ULTOSC - Ultimate Oscillator
    df["ultosc_7_14_28"] = ta.ULTOSC(df["high"], df["low"], df["close"], timeperiod1=7, timeperiod2=14, timeperiod3=28)
################################################################################################################
def get_indicators_momentum_willr(period_list):
    for i in period_list:
        df["willr_"+str(i)] = ta.WILLR(df["high"], df["low"], df["close"], timeperiod=i)


# todo: indicators outside TA-LIB (fe. CHOP, other from trafing course FXMAG (aligators etc.)

# VOLUME INDICATORS
# VOLUME INDICATORS
# VOLUME INDICATORS

def get_indicators_volume_chaikin_ad():
    df["chaikin_ad"] = ta.AD(df["high"], df["low"], df["close"], df["volume"])

def get_indicators_volume_chaikin_ad_oscillator():
    df["chaikin_ad_oscillator_3_10"] = ta.ADOSC(df["high"], df["low"], df["close"], df["volume"], fastperiod=3, slowperiod=10)

def get_indicators_volume_obv():
    df["chaikin_obv"] = ta.OBV(df["close"], df["volume"])

def get_indicators_volume_token_vol_perc(period_list):
    # certification: certified 20250216
    # period ind and 200 ind
    # jak ma sie wolumen do maksymalnego wolumenu z n okresow
    # osobny wskaznik dla 200 okresow - moze byc uniwersalny
    for i in period_list:
        df["token_vol_perc_"+str(i)] = df["volume"] / df["volume"].rolling(i).max()

# token indicators
# token indicators
# token indicators

# token ROC_BEFORE # ROC_PREV_PERIOD
def get_indicators_momentum_token_prev_period_roc(period_list):
    # ROC - Rate of change : ((price/prevPrice)-1)*100
    # info: low values means buy, high values means sell
    # result integer f.e. -11
    for i in period_list:
        df["token_pp_roc_"+str(i)] = ta.ROC(df["close"].shift(1) , timeperiod=i)
