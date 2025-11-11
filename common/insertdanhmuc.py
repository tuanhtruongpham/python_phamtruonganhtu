from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql

def insert_danhmuc(tendm, mota):
    connection = None
    cursor = None

    try:
        connection = connect_mysql()  # ✅ Gọi không cần tham số
        if connection is None:
            print("⚠️ Không thể kết nối MySQL.")
            return

        cursor = connection.cursor()
        sql = "INSERT INTO danhmuc (tendm, mota) VALUES (%s, %s)"
        values = (tendm, mota)

        cursor.execute(sql, values)
        connection.commit()
        print(f"✅ Đã thêm danh mục '{tendm}' thành công! ID mới: {cursor.lastrowid}")

    except Error as e:
        print(f"❌ Lỗi khi thêm danh mục: {e}")

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
            print("🔒 Đã đóng kết nối MySQL.")
