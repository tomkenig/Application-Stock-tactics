
create view bronze.v_tactics_tests as
select
    filename AS meta_filename,
    regexp_extract(filename, '.*/([^/]+)\.parquet$', 1) AS meta_file_id,
    file_row_number AS meta_file_row_number,
    tactic_id,
	download_settings_id,
	test_stake,
	buy_indicator_1_name,
	buy_indicator_1_value,
	buy_indicator_1_operator,
	buy_indicator_2_name,
	buy_indicator_2_value,
	buy_indicator_2_operator,
	buy_indicator_3_name,
	buy_indicator_3_value,
	buy_indicator_3_operator,
	buy_indicator_4_name,
	buy_indicator_4_value,
	buy_indicator_4_operator,
	buy_indicator_5_name,
	buy_indicator_5_value,
	buy_indicator_5_operator,
	sell_indicator_1_name,
	sell_indicator_1_value,
	sell_indicator_1_operator,
	sell_indicator_1_functions,
	yield_expected,
	wait_periods,
	stoploss,
	stock_fee,
	tactic_session_uuid,
	tactic_status_id,
	tactic_group_id,
	worker_id,
	insert_timestamp
from
	parquet_scan('.../datastore/stock_dwh/bronze/tactics_tests/**/*.parquet');

-- selecT * from bronze.v_tactics_tests;




create view bronze.v_tactics_tests_results as
select
    filename AS meta_filename,
    regexp_extract(filename, '.*/([^/]+)\.parquet$', 1) AS meta_file_id,
    file_row_number AS meta_file_row_number,
	tactic_id,
	result_string_1,
	result_string_2,
	result_string_3,
	score_1,
	score_2,
	score_3,
	score_4,
	worker_id,
	insert_timestamp_utc,
	download_settings_id,
	tactic_group_id
from
	parquet_scan('.../datastore/stock_dwh/bronze/tactics_tests_results/**/*.parquet');

-- selecT * from bronze.v_tactics_tests_results;


create view bronze.v_tactics_groups as
select
    filename AS meta_filename,
    regexp_extract(filename, '.*/([^/]+)\.parquet$', 1) AS meta_file_id,
    file_row_number AS meta_file_row_number,
	tactic_group_id,
	tactic_group_name,
	tactic_group_category,
	tactic_group_status_id,
	tactic_group_priority,
	tactic_group_data,
	buy_indicator_functions,
	iteration_start_uxtimestamp,
	insert_timestamp
from
	parquet_scan('.../datastore/stock_dwh/bronze/tactics_groups/**/*.parquet');

-- selecT * from bronze.v_tactics_groups;




create view bronze.v_tactics_workers as
select
    filename AS meta_filename,
    regexp_extract(filename, '.*/([^/]+)\.parquet$', 1) AS meta_file_id,
    file_row_number AS meta_file_row_number,
	worker_id,
	worker_hostname,
	worker_ipaddress,
	insert_timestamp
from
	parquet_scan('.../datastore/stock_dwh/bronze/tactics_workers/**/*.parquet');


-- selecT * from bronze.v_tactics_workers;





create or replace view gold.v_fact_tactics as 
--select 
-- *
--from (
select 
ttr.tactic_id, 
tg.tactic_group_name,
ttr.result_string_1,
ttr.result_string_2,
ttr.result_string_3,
ttr.score_1,
ttr.score_2,
ttr.score_3,
ttr.score_4,
tt.download_settings_id,
tt.tactic_group_id,
tt.test_stake,
tt.buy_indicator_1_name,
tt.buy_indicator_1_value,
tt.buy_indicator_1_operator,
tt.buy_indicator_2_name,
tt.buy_indicator_2_value,
tt.buy_indicator_2_operator,
tt.buy_indicator_3_name,
tt.buy_indicator_3_value,
tt.buy_indicator_3_operator,
tt.buy_indicator_4_name,
tt.buy_indicator_4_value,
tt.buy_indicator_4_operator,
tt.buy_indicator_5_name,
tt.buy_indicator_5_value,
tt.buy_indicator_5_operator,
tt.sell_indicator_1_name,
tt.sell_indicator_1_value,
tt.sell_indicator_1_operator,
tt.sell_indicator_1_functions,
tt.yield_expected,
tt.wait_periods,
tt.stoploss,
tt.stock_fee,
tt.tactic_status_id
    ,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2020')::INTEGER AS tst_is_buy_signal_2020
	,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2021')::INTEGER AS tst_is_buy_signal_2021
	,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2022')::INTEGER AS tst_is_buy_signal_2022
    ,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2023')::INTEGER AS tst_is_buy_signal_2023
    ,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2024')::INTEGER AS tst_is_buy_signal_2024
    ,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2025')::INTEGER AS tst_is_buy_signal_2025
    ,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2026')::INTEGER AS tst_is_buy_signal_2026
    ,json_extract_string(ttr.result_string_2, '$.tst_is_buy_signal.2027')::INTEGER AS tst_is_buy_signal_2027
    ,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2020')::DOUBLE AS tst_single_game_earn_minus_fees_2020
	,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2021')::DOUBLE AS tst_single_game_earn_minus_fees_2021
	,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2022')::DOUBLE AS tst_single_game_earn_minus_fees_2022
    ,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2023')::DOUBLE AS tst_single_game_earn_minus_fees_2023
    ,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2024')::DOUBLE AS tst_single_game_earn_minus_fees_2024
    ,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2025')::DOUBLE AS tst_single_game_earn_minus_fees_2025
    ,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2026')::DOUBLE AS tst_single_game_earn_minus_fees_2026   
    ,json_extract_string(ttr.result_string_2, '$.tst_single_game_earn_minus_fees.2027')::DOUBLE AS tst_single_game_earn_minus_fees_2027   
FROM 
	bronze.v_tactics_tests_results ttr
	join bronze.v_tactics_tests tt on 1=1 
	and tt.tactic_id = ttr.tactic_id
	join bronze.v_tactics_groups tg on 1=1
	and ttr.tactic_group_id = tg.tactic_group_id
where 1=1
--and ttr.result_string_2 like '%2026%'
--and ttr.result_string_2 like '%2025%'
--and ttr.result_string_2 like '%2024%'
--and ttr.result_string_2 like '%2023%'
-- and ttr.score_4=1 
-- and tt.wait_periods <= 20
-- AND ttr.score_3 >= 0.7
-- order by ttr.score_2 desc
--)
-- order by tst_single_game_earn_minus_fees_2026 desc nulls last
;







create or replace view gold.v_agg_tactics_stats as 
selecT 
ft.tactic_group_name
,download_settings_id
,count(1) as tactics_count
,min(score_1) as min_score_1
,max(score_1) as max_score_1
,min(score_2) as min_score_2
,max(score_2) as max_score_2
,min(score_3) as min_score_3
,max(score_3) as max_score_3
,min(score_4) as min_score_4
,max(score_4) as max_score_4
from gold.v_fact_tactics ft
where 1=1
group by 
ft.tactic_group_name
,download_settings_id
;

