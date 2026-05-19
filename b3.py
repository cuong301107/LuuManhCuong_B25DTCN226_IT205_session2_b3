# Nhập name
# Nhập age (dạng chuỗi)

# name rỗng, bắt validate
# Thử chuyển age sang số nguyên
# Nếu lỗi chuyển kiểu:
#     In lỗi và kết thúc

# Nếu age < 0 or age > 150:
#     In lỗi và kết thúc

# Nếu age < 6:
#     priority = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
# Elif age >= 80:
#     priority = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
# Ngược lại:
#     priority = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

# In Phiếu khám bệnh:
   
# bài làm :
print("---- HE THONG KHOI TAO & PHAN LUONG BENH AN SO ----")

patient_name = input("Nhap ho va ten benh nhan: ")
patient_age_raw = input("Nhap tuoi benh nhan: ")

#validate
if not patient_name or patient_name.strip() == "":
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    try:
        patient_age = int(patient_age_raw)
    except ValueError:
        print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    else:
        if patient_age < 0 or patient_age > 150:
            print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
        else:
            #  Phan luong
            if patient_age < 6:
                priority = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
            elif patient_age >= 80:
                priority = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
            else:
                priority = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

            print("\n---- PHIEU KHAM BENH DIEN TU ----")
            print(f"Ho va ten: {patient_name.strip()}")
            print(f"Tuoi: {patient_age}")
            print(f"Phan luong: {priority}")
            print("---- KET THUC ----")
