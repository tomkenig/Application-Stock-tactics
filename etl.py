"""
Name: etl.py
Desc: Export all tables to parquet store, partitionned. Manifest file added
Version: 1.02.20251221.2012
Author: token
"""
import measures_and_dimensions as md
from db_works import db_connect
import pyarrow as pa
import pyarrow.parquet as pq
import os
import shutil
import json
from datetime import datetime, timezone


def clear_output_directory(path: str):
    if not os.path.exists(path):
        return

    for item in os.listdir(path):
        # NIE usuwamy manifestów ani backupów
        if item.startswith("_manifest_") or item.startswith("_backup_"):
            continue

        item_path = os.path.join(path, item)

        if os.path.isdir(item_path):
            shutil.rmtree(item_path)
        else:
            os.remove(item_path)



def write_manifest(
    output_path: str,
    table_name: str,
    total_rows: int,
    chunk_size: int,
    partition_cols: list[str],
    generated_files: list[str],
    schema_info: list
):
    now_utc = datetime.now(timezone.utc)

    manifest = {
        "table_name": table_name,
        "snapshot_timestamp": now_utc.strftime("%Y-%m-%d %H:%M:%S UTC"),
        "snapshot_timestamp_utc": int(now_utc.timestamp()),   # 🔥 UNIX timestamp
        "total_rows": total_rows,
        "chunk_size": chunk_size,
        "partition_columns": partition_cols,
        "generated_files": generated_files,
        "schema": [
            {"column": col_name, "type": col_type}
            for col_name, col_type, *_ in schema_info
        ]
    }

    manifest_path = os.path.join(
        output_path,
        f"_manifest_{now_utc.strftime('%Y%m%d_%H%M%S')}.json"
    )

    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=4)

    print(f"Manifest written: {manifest_path}")

MYSQL_TO_ARROW = {
    "int": pa.int64(),
    "bigint": pa.int64(),
    "smallint": pa.int32(),
    "tinyint": pa.int32(),
    "varchar": pa.string(),
    "text": pa.string(),
    "datetime": pa.timestamp("s"),
    "timestamp": pa.timestamp("s"),
    "float": pa.float32(),
    "double": pa.float64(),
    "decimal": pa.float64(),
}

def export_snapshot_to_parquet(
    table_name: str,
    chunk_size: int,
    output_path: str,
    partition_cols: list[str] = None,
    overwrite: bool = False
):
    # 0. Mysql Connection
    cursor, cnxn = db_connect()

    # 1. Load MySQL schema
    cursor.execute(f"DESCRIBE {table_name}")
    schema_info = cursor.fetchall()

    # 2. Create Arrow schema
    arrow_fields = []
    for col_name, col_type, *_ in schema_info:
        base_type = col_type.split("(")[0]
        arrow_type = MYSQL_TO_ARROW.get(base_type, pa.string())
        arrow_fields.append(pa.field(col_name, arrow_type))

    arrow_schema = pa.schema(arrow_fields)

    # 3. Record count
    cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
    total_rows = cursor.fetchone()[0]

    print(f"Exporting snapshot of {table_name}: {total_rows} rows")

    # 4. Prepare output directory
    os.makedirs(output_path, exist_ok=True)

    # 🔥 NEW: overwrite logic
    if overwrite and not partition_cols:
        print(f"Overwrite=True → clearing directory: {output_path}")
        clear_output_directory(output_path)

    offset = 0

    # osobny licznik plików dla każdej partycji
    partition_counters = {}

    # lista wygenerowanych plików do manifestu
    generated_files = []

    while offset < total_rows:
        cursor.execute(
            f"SELECT * FROM {table_name} LIMIT {chunk_size} OFFSET {offset}"
        )
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]

        # 4. Validation and type conversion
        arrays = []
        for idx, col in enumerate(columns):
            col_values = [row[idx] for row in rows]
            field = arrow_schema.field(col)

            # Convert datetime → timestamp
            if pa.types.is_timestamp(field.type):
                col_values = [
                    int(v.timestamp()) if v is not None else None
                    for v in col_values
                ]

            arrays.append(pa.array(col_values, type=field.type))

        # 5. Create Arrow Table
        table = pa.Table.from_arrays(arrays, schema=arrow_schema)

        # 6. Partitioning logic
        if partition_cols:
            df = table.to_pydict()

            # group rows by partition values
            partitions = {}
            for row_idx in range(len(rows)):
                key = tuple(df[col][row_idx] for col in partition_cols)
                if key not in partitions:
                    partitions[key] = {col: [] for col in columns}
                for col in columns:
                    partitions[key][col].append(df[col][row_idx])

            # write each partition separately
            for key, part_dict in partitions.items():
                # build partition path
                part_path = output_path
                for col_name, value in zip(partition_cols, key):
                    part_path = os.path.join(part_path, f"{col_name}={value}")

                # Clear each partition only once per export.
                if key not in partition_counters:
                    if overwrite and os.path.isdir(part_path):
                        shutil.rmtree(part_path)

                    partition_counters[key] = 0

                os.makedirs(part_path, exist_ok=True)

                part_number = partition_counters[key]
                partition_counters[key] += 1

                # build arrow table for this partition
                part_arrays = [
                    pa.array(part_dict[col], type=arrow_schema.field(col).type)
                    for col in columns
                ]
                part_table = pa.Table.from_arrays(part_arrays, schema=arrow_schema)

                file_path = os.path.join(part_path, f"part_{part_number}_{datetime.now().strftime("%Y%m%d_%H%M%S%f")}.parquet")
                pq.write_table(part_table, file_path, compression="snappy")

                generated_files.append(file_path)
                print(f"Written partition: {file_path}")

        else:
            # no partitioning → single file numbering
            part_number = offset // chunk_size
            file_path = os.path.join(output_path, f"part_{part_number}_{datetime.now().strftime("%Y%m%d_%H%M%S%f")}.parquet")
            pq.write_table(table, file_path, compression="snappy")

            generated_files.append(file_path)
            print(f"Written: {file_path}")

        offset += chunk_size

    cursor.close()
    cnxn.close()

    # 🔥 zapis manifestu
    write_manifest(
        output_path=output_path,
        table_name=table_name,
        total_rows=total_rows,
        chunk_size=chunk_size,
        partition_cols=partition_cols,
        generated_files=generated_files,
        schema_info=schema_info
    )

    print("Snapshot export completed.")



if __name__ == "__main__":
    print("do script")
    app_conf = md.get_settings_json()

    # export_snapshot_to_parquet(table_name="stock_dwh.binance_download_settings",
    #                            chunk_size=500_000,
    #                            output_path=app_conf["results_parquet_dir_path"] + "binance_download_settings",
    #                            overwrite=True
    #                             )

    export_snapshot_to_parquet(table_name="stock_dwh.tactics_groups",
                               chunk_size=500_000,
                               output_path=app_conf["results_parquet_dir_path"] + "tactics_groups",
                               overwrite=True
                                )

    export_snapshot_to_parquet(table_name="stock_dwh.tactics_workers",
                               chunk_size=500_000,
                               output_path=app_conf["results_parquet_dir_path"] + "tactics_workers",
                               overwrite=True
                                )
    # Przy overwrite=True usuwane są tylko partycje obecne w eksportowanych danych, każda raz na eksport. Pozostałe zostają.
    export_snapshot_to_parquet(table_name="stock_dwh.tactics_tests", # 
                               chunk_size=500_000,
                               output_path=app_conf["results_parquet_dir_path"] + "tactics_tests",
                               partition_cols=["download_settings_id", "tactic_group_id"],
                               overwrite=True
                                )
