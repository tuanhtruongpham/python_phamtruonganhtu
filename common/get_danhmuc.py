from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql  # ✅ dùng lại hàm kết nối

def get_all_danhmuc():
    """
    📋 Lấy danh sách tất cả các danh mục trong bảng 'danhmuc'.
    Trả về danh sách tuple [(madm, tendm, mota), ...]
    """
    connection = None
    cursor = None
    danh_sach = []

    try:
        # 🔌 Kết nối MySQL
        connection = connect_mysql()
        if connection is None:
            print("⚠️ Không thể kết nối MySQL.")
            return danh_sach

        cursor = connection.cursor()
        sql = "SELECT madm, tendm, mota FROM danhmuc ORDER BY madm ASC"
        cursor.execute(sql)
        danh_sach = cursor.fetchall()

        if len(danh_sach) == 0:
            print("⚠️ Không có danh mục nào trong cơ sở dữ liệu.")
        else:
            print("📋 Danh sách danh mục:")
            for dm in danh_sach:
                print(f"🆔 {dm[0]} | 📦 {dm[1]} | 📝 {dm[2]}")

    except Error as e:
        print(f"❌ Lỗi khi lấy danh sách danh mục: {e}")

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
            print("🔒 Đã đóng kết nối MySQL.")

    return danh_sach
