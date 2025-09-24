import sqlite3
import pandas as pd

try:
    sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
    cursor = sqliteConnection.cursor()
    print("DB Init")

    query = "SELECT * FROM InvoiceLine LIMIT 5;"
    cursor.execute(query)

    df = pd.DataFrame(cursor.fetchall())
    print(df)

    cursor.close()

except sqlite3.Error as error:
    print("Error occured - ", error)

finally:
    if sqliteConnection:
        sqliteConnection.close()
        print("SQLite Connection closed")



# Thay tên cột 1234... bằng gán tên cột
# import sqlite3
# import pandas as pd
#
# try:
#     sqliteConnection = sqlite3.connect('../databases/Chinook_Sqlite.sqlite')
#     cursor = sqliteConnection.cursor()
#     print("DB Init")
#
#     query = "SELECT * FROM InvoiceLine LIMIT 5;"
#     cursor.execute(query)
#
#     rows = cursor.fetchall()
#     col_names = [desc[0] for desc in cursor.description]  # Lấy tên cột từ cursor
#
#     df = pd.DataFrame(rows, columns=col_names)  # Gán tên cột vào DataFrame
#     print(df)
#
#     cursor.close()
#
# except sqlite3.Error as error:
#     print("Error occured - ", error)
#
# finally:
#     if 'sqliteConnection' in locals():
#         sqliteConnection.close()
#         print("SQLite Connection closed")
