from common.insertdanhmuc import insert_danhmuc
while True:
    tendm=input("Nhập vào tên danh mục")
    mota=input("NHập vào mô tả")
    insert_danhmuc(tendm,mota)
    con=input("Tiếp tục y, Thoát thì nhấn ký tự bất kỳ")
    if con!="y":
        break