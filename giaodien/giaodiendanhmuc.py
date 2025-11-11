import sys, os

from common.insertdanhmuc import insert_danhmuc

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import tkinter as tk
from tkinter import ttk, messagebox

from common.insertdanhmuc import insert_danhmuc as db_insert_danhmuc
from common.update_danhmuc import update_danhmuc as db_update_danhmuc, update_danhmuc
from common.delete_danhmuc import delete_danhmuc as db_delete_danhmuc, delete_danhmuc
from common.get_danhmuc import get_all_danhmuc as db_get_all_danhmuc


# -----------------------------
# 📋 Hiển thị danh sách danh mục
# -----------------------------
def load_danhmuc():
    for row in tree.get_children():
        tree.delete(row)
    data = db_get_all_danhmuc()
    for dm in data:
        tree.insert("", tk.END, values=dm)


# -----------------------------
# ➕ Thêm danh mục
# -----------------------------
def them_danhmuc():
    tendm = entry_ten.get().strip()
    mota = entry_mota.get().strip()
    if not tendm:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return

    db_insert_danhmuc(tendm, mota)
    load_danhmuc()
    entry_ten.delete(0, tk.END)
    entry_mota.delete(0, tk.END)


# -----------------------------
# ✏️ Sửa danh mục
# -----------------------------
def sua_danhmuc():
    selected = tree.selection()
    if not selected:
        messagebox.showinfo("Chú ý", "Vui lòng chọn danh mục cần sửa.")
        return

    madm = tree.item(selected[0], "values")[0]
    tendm = entry_ten.get().strip()
    mota = entry_mota.get().strip()
    if not tendm:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập tên danh mục!")
        return

    db_update_danhmuc(int(madm), tendm, mota)
    load_danhmuc()
    entry_ten.delete(0, tk.END)
    entry_mota.delete(0, tk.END)


# -----------------------------
# ❌ Xóa danh mục
# -----------------------------
def xoa_danhmuc():
    selected = tree.selection()
    if not selected:
        messagebox.showinfo("Chú ý", "Vui lòng chọn danh mục cần xóa.")
        return

    madm = tree.item(selected[0], "values")[0]
    if messagebox.askyesno("Xác nhận", f"Bạn có chắc muốn xóa danh mục ID {madm}?"):
        db_delete_danhmuc(int(madm))
        load_danhmuc()
        entry_ten.delete(0, tk.END)
        entry_mota.delete(0, tk.END)


# -----------------------------
# Khi chọn dòng -> hiển thị thông tin lên ô nhập
# -----------------------------
def chon_danhmuc(event):
    selected = tree.selection()
    if selected:
        item = tree.item(selected[0], "values")
        entry_ten.delete(0, tk.END)
        entry_ten.insert(0, item[1])
        entry_mota.delete(0, tk.END)
        entry_mota.insert(0, item[2])


# -----------------------------
# 🎨 Giao diện chính
# -----------------------------
root = tk.Tk()
root.title("Quản Lý Danh Mục")
root.geometry("760x500")
root.resizable(False, False)

frame_input = tk.LabelFrame(root, text="Thông tin danh mục", padx=10, pady=10)
frame_input.pack(fill="x", padx=10, pady=10)

tk.Label(frame_input, text="Tên danh mục:").grid(row=0, column=0, sticky="w", pady=5)
entry_ten = tk.Entry(frame_input, width=50)
entry_ten.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_input, text="Mô tả:").grid(row=1, column=0, sticky="w", pady=5)
entry_mota = tk.Entry(frame_input, width=50)
entry_mota.grid(row=1, column=1, padx=5, pady=5)

frame_buttons = tk.Frame(root)
frame_buttons.pack(fill="x", padx=10, pady=5)

btn_them = tk.Button(frame_buttons, text="➕ Thêm", width=15, )
btn_them.pack(side="left", padx=5)

btn_sua = tk.Button(frame_buttons, text="✏️ Sửa", width=15, )
btn_sua.pack(side="left", padx=5)

btn_xoa = tk.Button(frame_buttons, text="❌ Xóa", width=15, )
btn_xoa.pack(side="left", padx=5)

btn_reload = tk.Button(frame_buttons, text="🔄 Làm mới", width=15, )
btn_reload.pack(side="left", padx=5)

frame_table = tk.Frame(root)
frame_table.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("madm", "tendm", "mota")
tree = ttk.Treeview(frame_table, columns=columns, show="headings", height=12)
tree.heading("madm", text="Mã DM")
tree.heading("tendm", text="Tên Danh Mục")
tree.heading("mota", text="Mô Tả")

tree.column("madm", width=80, anchor="center")
tree.column("tendm", width=220)
tree.column("mota", width=420)

tree.pack(fill="both", expand=True)
tree.bind("<<TreeviewSelect>>", chon_danhmuc)

# 🟢 Load dữ liệu ban đầu
load_danhmuc()

root.mainloop()
