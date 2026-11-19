####################### after 2025/11/26
# todo: change tactics_test_results to dataframe and parquet export
# todo: create parquet DuckDB DWH based on mysql DWH names
# done:20251128 todo: TACTIC_GROUP_INSERTER - poprawic
# done:20251210 todo: patrzac na dane duuuuzo tracisz na braku stop losow - stop loss powinien byc - nawet ustawiony na -1*yield_expected
# todo: TACTIC_GROUP_INSERTER - create worker
# DONE:20251130 todo: handle iteration_start_date
# done:20251128  todo: tactic_generator.py - add LOAD DATA INFILE option
# todo: problem in tactic_generator - on run all recores get statuses 1 and 2
# todo: plan service hours
# todo: git
# todo: get 1m data
# todo: get eth data
# todo: create page with now features important in R&D
# todo: create good excel export tool without update tactic status
# todo: vw_tactics_tests_analysed need good index on rel





################################################# OLD
# todo: optimisation: database
# todo: opt: new worker: run simultaneously tactic generator > tactic tests > delete worst tactics and result>log stats> repeat
# todo: opt: move old tests and results to archive table
# todo: two db connections: 1- stock data 2- program data
# todo: dzielenie wsadow generatora - mniej wiecej 40k/50k/100k pierwsych rekordów idzie sprawdznie i szybko. Moze podzielic, wrzucic do plików i zainsertowac pliki (?)
# todo: by badać dywergencje wg. mnbie najpierw należy ustandaryzowac zmienne, a nastepnie badac w nich powiekszenie rozstepu
# todo: obsłużyć timeout
# todo: dac opcje na proste logi np kropka w terminaly co 1000 ladowan
# pomiedzy insertami rozlaczac sie z baza
# moze dodacx dodatkowy status po 1 - w toku, dzielone (?)
# moze nie trzeba wrzucac do pliku, a trzymac w pamieci!
# czy pierwsze wystapienie sygnalu by ma generowac buy, czy takze kade kolejne
# wskazaniki z duzym interwalem na dlugich okresach czasu powinny byc iunaczej testowane - przykladowo 1w przy okresach 200 zawsze wskaze plus, choć rzadko.
# w/w nie powinno być szacowane wg. liczby buy na plus, bo bedzie ich niewiele, choc moga byc to mocne sygnaly
# niepelne lata jak 2017 i 2025 moga zaburzac statystyki - warto je pominac w analizach



##################### ANALIZA WYNIKOW:
# niektore wskazniki np ROC moga dawac z czasem coraz mniej sygnałów - prawdopodobnie daja tyle samo, ale na innych wartosciach
## np dobry ROC to -11, ale w latach 2022+ top juz 6 lub 7!!! to sie zmienia w miare mniejszej zmiennosci wskaznika w miare lat !!!



# todo: handle more than one indicator
## fix table to handle more than 1 indicators (tactics_tests)
## fix tactic_group_inserter.py
## fix tactic_generstor.py
## fix measures_and_dimensions.py
## separate buy_indicator_1_functions and rename to buy_indicator_functions
0
tactic_id
1
download_settings_id
2
test_stake
3
buy_indicator_1_name
4
buy_indicator_1_value
5
buy_indicator_1_operator
6
buy_indicator_2_name
7
buy_indicator_2_value
8
buy_indicator_2_operator

# ",buy_indicator_3_name, buy_indicator_3_value, buy_indicator_3_operator "
# ",buy_indicator_4_name, buy_indicator_4_value, buy_indicator_4_operator "
# ",buy_indicator_5_name, buy_indicator_5_value, buy_indicator_5_operator "

9
buy_indicator_functions
10
yield_expected
11
wait_periods
12
stock_fee