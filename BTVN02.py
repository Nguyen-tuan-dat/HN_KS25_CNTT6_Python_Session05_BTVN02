branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    total_students = 0 
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    print(f"Chi nhánh {branch}: {total_students} học viên")

# Lỗi logic của chương trình nằm ở vị trí khai báo biến total_students = 0.
# Biến này hiện đang được đặt ở bên ngoài cả hai vòng lặp. Điều này có nghĩa là
# biến total_students chỉ được khởi tạo về 0 duy nhất một lần khi chương trình bắt đầu chạy,
# thay vì được làm mới (reset) sau mỗi lần chuyển sang chi nhánh mới.