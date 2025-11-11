from common.update_danhmuc import update_danhmuc

while True:
    madm = input("Nhập vào Mã danh mục")
    tendm=input("Nhập vào tên danh mục")
    mota=input("NHập vào mô tả")
    update_danhmuc(madm,tendm,mota)
    con=input("Tiếp tục y, Thoát thì nhấn ký tự bất kỳ")
    if con!="y":
        break