# todo: v0.02: IDEA: TACTCS CAN BE GENERATED IN MEM FROM SQL VIEW OR SCRIPT. tHERE IS NO NEED TO INSERT TACTICS INTO
# todo: v0.02: you car remove var creation later. It can be in the next step, while creating crosslists

# libs
import measures_and_dimensions as md
from db_works import db_connect
import itertools
import json
import errhandler as eh
import pandas as pd
import time
import os

def get_tactics_group_json():
    schema = app_conf["db_tactics_schema_name"]
    table = app_conf["db_tactics_groups_table_name"]

    try:
        # Pobierz jeden rekord
        select_query = f"""
            SELECT tactic_group_id, tactic_group_data
            FROM {schema}.{table}
            WHERE tactic_group_status_id = 0
            ORDER BY tactic_group_id
            LIMIT 1
        """

        cursor.execute(select_query)
        row = cursor.fetchone()

        if row is None:
            return None, None  # brak danych do przetworzenia

        tactic_group_id, tactic_group_data_raw = row

        # Aktualizacja statusu
        update_query = f"""
            UPDATE {schema}.{table}
            SET tactic_group_status_id = 1
            WHERE tactic_group_id = ?
        """

        cursor.execute(update_query, (tactic_group_id,))
        cnxn.commit()

        # Konwersja JSON
        tactics_group_data_json = json.loads(tactic_group_data_raw)
        return tactics_group_data_json, tactic_group_id

    except Exception as e:
        eh.errhandler_log(e)
        return None, None


if __name__ == "__main__":
    # get configuration
    app_conf = md.get_settings_json()
    cursor, cnxn = db_connect()
    # get data from tactic group
    tactics_group_data_json, tactic_group_id = get_tactics_group_json()

    # Pobranie rodzaju kartezjana (grupy sparowane)

    print(tactics_group_data_json)

    paired_groups = tactics_group_data_json["paired_groups"]
    print(paired_groups)

    # Usuniecie kolumn, które nie moga być crossowane
    tactics_group_data_json = {k: v for k, v in tactics_group_data_json.items() if k not in ["paired_groups"]}
    print(tactics_group_data_json)

    # Normalizacja wartości do list
    normalized_data = {k: (v if isinstance(v, list) else [v]) for k, v in tactics_group_data_json.items()}

    # Tworzenie listy par dla każdej grupy
    paired_sets = []
    for group in paired_groups:
        # Sprawdzanie, czy wszytkie kolumny w grupie maja te samą długosc
        lengths = [len(normalized_data[col]) for col in group]
        if len(set(lengths)) != 1:
            raise ValueError(f"Columns in group {group} has different lenght: {lengths}")
        # Tworzenie listy krotek - pozycja indeksowa
        paired_sets.append([tuple(normalized_data[col][i] for col in group) for i in range(lengths[0])])

    # Usuwanie kolumn z grup z głownego zestawu
    keys = [k for k in normalized_data.keys() if all(k not in group for group in paired_groups)]
    values = [normalized_data[k] for k in keys]

    # Kartezjan dla pozostalych
    cartesian_product = itertools.product(*values)

    # Connection to pairs
    result = []
    for combo in cartesian_product:
        base_dict = dict(zip(keys, combo))
        # Dla kazdej kombinacji grup parowanych
        for pair_group in itertools.product(*paired_sets):
            row = base_dict.copy()
            # Rozpakowanie kazdej z grup
            for g_idx, group in enumerate(paired_groups):
                for col_idx, col_name in enumerate(group):
                    row[col_name] = pair_group[g_idx][col_idx]
            result.append(row)

    # Number of
    print(f"Number of combinations: {len(result)}")

    df = pd.DataFrame(result)

    # create df to export to CSV:
    time.sleep(2)
    df["stock_fee"] = df["test_stake"] * df["standard_fee"] + (df["test_stake"] + df["yield_expected"]) * df["standard_fee"] # real stock fee buy+sell
    df["tactic_status_id"] = 0
    df["tactic_group_id"] = tactic_group_id
    print(df)

    # export to CSV:
    timestamp = int(time.time())
    csv_export_file = f'{app_conf["tmp_dir_path"]}export_tactic_generator_file_{timestamp}.csv'
    df.to_csv(csv_export_file,
              columns=["download_settings_id","test_stake","buy_indicator_1_name","buy_indicator_1_value","buy_indicator_1_operator","buy_indicator_2_name","buy_indicator_2_value","buy_indicator_2_operator","buy_indicator_3_name","buy_indicator_3_value","buy_indicator_3_operator","buy_indicator_4_name","buy_indicator_4_value","buy_indicator_4_operator","buy_indicator_5_name","buy_indicator_5_value","buy_indicator_5_operator","yield_expected","wait_periods","stoploss","stock_fee","tactic_status_id","tactic_group_id"],
              index=False)
    time.sleep(2)

    # import data to DB
    try:
        with cnxn.cursor() as cursor:
            sql = f"""
            LOAD DATA LOCAL INFILE '{csv_export_file}'
            INTO TABLE {app_conf["db_tactics_schema_name"]}.{app_conf["db_tactics_table_name"]}
            FIELDS TERMINATED BY ',' ENCLOSED BY '"'
            LINES TERMINATED BY '\\n'
            IGNORE 1 LINES
            (download_settings_id,test_stake,buy_indicator_1_name,buy_indicator_1_value,buy_indicator_1_operator,buy_indicator_2_name,buy_indicator_2_value,buy_indicator_2_operator,buy_indicator_3_name,buy_indicator_3_value,buy_indicator_3_operator,buy_indicator_4_name,buy_indicator_4_value,buy_indicator_4_operator,buy_indicator_5_name,buy_indicator_5_value,buy_indicator_5_operator,yield_expected,wait_periods,stoploss,stock_fee,tactic_status_id,tactic_group_id);
            """
            cursor.execute(sql)
        cnxn.commit()
        print("infile load")
    finally:
        cnxn.close()

    cursor, cnxn = db_connect()
    # remove CSV
    os.remove((csv_export_file))
    print('csv file deleted')

    # update none to NULL
    schema = app_conf["db_tactics_schema_name"]
    table = app_conf["db_tactics_table_name"]

    query_template = """
        UPDATE {schema}.{table}
        SET {col}_name = NULL,
            {col}_value = NULL,
            {col}_operator = NULL
        WHERE {col}_name = 'none'
    """

    for i in range(2, 6):
        col = f"buy_indicator_{i}"
        query = query_template.format(schema=schema, table=table, col=col)
        cursor.execute(query)

    cnxn.commit()

    # change status for processed tactic group
    try:
        query = f"""
            UPDATE {app_conf['db_tactics_schema_name']}.{app_conf['db_tactics_groups_table_name']}
            SET tactic_group_status_id = 2
            WHERE tactic_group_id = ?
        """

        cursor.execute(query, (tactic_group_id,))
        cnxn.commit()

        print("insert done, update done")

    except Exception as e:
        eh.errhandler_log(e)





