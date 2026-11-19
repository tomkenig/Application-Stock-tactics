# import pandas as pd
# import sqlalchemy
#
# # Połączenie do MySQL
# engine = sqlalchemy.create_engine("mysql+pymysql://stock_dwh_user:IGWwlJhglCs6BQFnraYv@token-pc:3306/stock_dwh")
#
# # Wczytanie tabeli w kawałkach (chunksize)
# chunksize = 1000000
# for i, chunk in enumerate(pd.read_sql("SELECT * FROM stock_dwh.vw_tactics_tests_analysed_new ", engine, chunksize=chunksize)):
#     chunk.to_parquet(f"c:\\token\\my_table_part{i}.parquet", engine="pyarrow", index=False)



import os
import pandas as pd
import sqlalchemy

import os
import pandas as pd
import sqlalchemy

def export_mysql_to_parquet(
    connection_string: str,
    query: str,
    output_dir: str,
    partition_cols: list = None,
    chunksize: int = 100_000,
    use_offset: bool = False,
    step: int = 200_000   # liczba rekordów na porcję przy paginacji
):
    """
    Eksportuje dane z MySQL do plików Parquet.
    - Jeśli use_offset=False → pobiera w chunkach (pd.read_sql z chunksize).
    - Jeśli use_offset=True → rozbija zapytanie na porcje LIMIT/OFFSET.
    - Możesz podać partition_cols (lista kolumn) aby zapisywać w podfolderach wg wartości tych kolumn.
    """

    engine = sqlalchemy.create_engine(connection_string)
    os.makedirs(output_dir, exist_ok=True)

    total_rows = 0
    file_idx = 0

    if use_offset:
        offset = 0
        while True:
            paged_query = f"{query} LIMIT {step} OFFSET {offset}"
            df = pd.read_sql(paged_query, engine)
            if df.empty:
                break
            total_rows += len(df)

            if partition_cols and all(col in df.columns for col in partition_cols):
                for values, df_part in df.groupby(partition_cols):
                    part_dir = output_dir
                    for col, val in zip(partition_cols, values if isinstance(values, tuple) else (values,)):
                        part_dir = os.path.join(part_dir, f"{col}={val}")
                    os.makedirs(part_dir, exist_ok=True)
                    df_part.to_parquet(
                        os.path.join(part_dir, f"part_{file_idx}.parquet"),
                        engine="pyarrow",
                        index=False
                    )
            else:
                df.to_parquet(
                    os.path.join(output_dir, f"part_{file_idx}.parquet"),
                    engine="pyarrow",
                    index=False
                )

            file_idx += 1
            offset += step

    else:
        # tryb chunków
        for i, chunk in enumerate(pd.read_sql(query, engine, chunksize=chunksize)):
            total_rows += len(chunk)
            if partition_cols and all(col in chunk.columns for col in partition_cols):
                for values, df_part in chunk.groupby(partition_cols):
                    part_dir = output_dir
                    for col, val in zip(partition_cols, values if isinstance(values, tuple) else (values,)):
                        part_dir = os.path.join(part_dir, f"{col}={val}")
                    os.makedirs(part_dir, exist_ok=True)
                    df_part.to_parquet(
                        os.path.join(part_dir, f"part_{i}.parquet"),
                        engine="pyarrow",
                        index=False
                    )
            else:
                chunk.to_parquet(
                    os.path.join(output_dir, f"part_{i}.parquet"),
                    engine="pyarrow",
                    index=False
                )

    print(f"Eksport zakończony. Łącznie zapisano {total_rows} rekordów.")

if __name__ == "__main__":
    export_mysql_to_parquet(
        connection_string="mysql+pymysql://stock_dwh_user:IGWwlJhglCs6BQFnraYv@token-pc:3306/stock_dwh",
        query="SELECT * FROM stock_dwh.binance_download_settings",
        output_dir="c:/token/binance_download_settings",
        partition_cols=[],   # partycjonowanie po dwóch kolumnach
        chunksize=200_000
    )
