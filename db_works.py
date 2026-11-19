# Stock tactics v0.01
# libs
#import mysql.connector  # https://dev.mysql.com/doc/connector-python/en/
# import mysql
import mariadb as mysql
import json



# get database connection credentials from JSON file
def get_conn_settings_from_json():
    with open("db_credentials.json") as json_conf:
        sql_db_conn = (json.load(json_conf))
    print("get_conn_settings_from_json done")
    return sql_db_conn

# connection to db
def db_connect():
    sql_db_conn = get_conn_settings_from_json()
    cnxn = mysql.connect(user=sql_db_conn["user"],
                                   password=sql_db_conn["password"],
                                   host=sql_db_conn["host"],
                                   database=sql_db_conn["database"],
				                   local_infile=True)
    cursor = cnxn.cursor()
    print("db_connect done")
    return cursor, cnxn