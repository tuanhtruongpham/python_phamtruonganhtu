import mysql.connector
from mysql.connector import Error

def connect_mysql(host='localhost', user='root', password='', database='quanlynhathuocankhang'):
    """
    Hàm kết nối đến MySQL Database.
    Trả về đối tượng connection nếu thành công, hoặc None nếu thất bại.
    """
    connection = None
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )

        if connection.is_connected():
            db_info = connection.get_server_info()
            print(f"✅ Đã kết nối tới MySQL Server version {db_info}")
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            print(f"📂 Đang sử dụng cơ sở dữ liệu: {record[0]}")
            cursor.close()
            return connection

    except Error as e:
        print(f"❌ Lỗi khi kết nối MySQL: {e}")
        return None
