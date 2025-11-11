from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql

def delete_danhmuc(madm):
    connection = None
    cursor = None

    try:
        connection = connect_mysql()
        if connection is None:
            print("⚠️ Không thể kết nối MySQL.")
            return

        cursor = connection.cursor()
        sql = "DELETE FROM danhmuc WHERE madm = %s"
        cursor.execute(sql, (madm,))
        connection.commit()

        if cursor.rowcount > 0:
            print(f"✅ Đã xóa danh mục có ID = {madm} thành công!")
        else:
            print(f"⚠️ Không tìm thấy danh mục có ID = {madm}.")

    except Error as e:
        print(f"❌ Lỗi khi xóa danh mục: {e}")

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
            print("🔒 Đã đóng kết nối MySQL.")
