
create view bronze.v_tactics_tests as
select
    filename AS meta_filename,
    regexp_extract(filename, '.*/([^/]+)\.parquet$', 1) AS meta_file_id,
    file_row_number AS meta_file_row_number,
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