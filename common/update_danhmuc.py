from mysql.connector import Error
from ketnoidb.ketnoi_mysql import connect_mysql  # ✅ dùng lại hàm kết nối

def update_danhmuc(madm, tendm_moi, mota_moi):
    """
    🔄 Cập nhật tên và mô tả danh mục theo mã (madm).

    ⚙️ Tham số:
        - madm: mã danh mục cần cập nhật (int)
        - tendm_moi: tên danh mục mới (str)
        - mota_moi: mô tả danh mục mới (str)
    """
    connection = None
    cursor = None

    try:
        # 🔌 Kết nối MySQL
        connection = connect_mysql()
        if connection is None:
            print("⚠️ Không thể kết nối MySQL.")
            return

        cursor = connection.cursor()
        sql = "UPDATE danhmuc SET tendm = %s, mota = %s WHERE madm = %s"
        values = (tendm_moi, mota_moi, madm)
        cursor.execute(sql, values)
        connection.commit()

        if cursor.rowcount > 0:
            print(f"✅ Đã cập nhật danh mục ID = {madm} thành công!")
        else:
            print(f"⚠️ Không tìm thấy danh mục có ID = {madm}.")

    except Error as e:
        print(f"❌ Lỗi khi cập nhật danh mục: {e}")

    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None and connection.is_connected():
            connection.close()
            print("🔒 Đã đóng kết nối MySQL.")
