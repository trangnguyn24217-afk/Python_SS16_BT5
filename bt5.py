# ==================== DỮ LIỆU BAN ĐẦU ====================

er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


# ==================== HÀM PHỤ TRỢ ====================

def find_patient_index(patients, er_id):
    """Trả về index của bệnh nhân theo mã ER, hoặc -1 nếu không tìm thấy."""
    er_id = er_id.strip().upper()
    for i in range(len(patients)):
        parts = patients[i].split("|")
        if parts[0] == er_id:
            return i
    return -1


def extract_vital_value(vital_string):
    """
    Nhận chuỗi dạng 'HR:115' hoặc 'TEMP:39.5'.
    Dùng split(':') lấy phần sau dấu ':' rồi ép float.
    Trả về float, hoặc -1.0 nếu không hợp lệ.
    """
    try:
        return float(vital_string.split(":")[1])
    except (IndexError, ValueError):
        return -1.0


def input_valid_vital(prompt, min_val):
    """
    Vòng lặp nhập sinh hiệu đến khi hợp lệ.
    Kiểm tra là số và lớn hơn min_val.
    Trả về chuỗi số hợp lệ.
    """
    while True:
        value = input(prompt).strip()
        # Kiểm tra là số (cho phép dấu thập phân)
        if not value.replace(".", "", 1).isdigit():
            print(f"Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn {min_val}!")
            continue
        if float(value) <= min_val:
            print(f"Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng {min_val}!")
            continue
        return value


# ==================== CHỨC NĂNG CHÍNH ====================

def display_dashboard(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("--- BẢNG THEO DÕI CA CẤP CỨU " + "-" * 40)
    for i in range(len(patients)):
        parts = patients[i].split("|")
        ma_er    = parts[0]
        ten_bn   = parts[1]
        hr_val   = extract_vital_value(parts[2])
        temp_val = extract_vital_value(parts[3])
        print(f"{i + 1}. [{ma_er}] {ten_bn:<18} | Nhịp tim: {int(hr_val)} bpm | Nhiệt độ: {temp_val} °C")
    print("-" * 65)


def admit_patient(patients):
    print("--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    # Nhập và kiểm tra mã ER
    ma_er = input("Nhập mã ER: ").strip().upper()
    if ma_er == "":
        print("Mã ER không được để trống!")
        return
    if find_patient_index(patients, ma_er) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return

    # Nhập và kiểm tra tên bệnh nhân
    ten_bn = input("Nhập tên bệnh nhân: ").strip().title()
    if ten_bn == "":
        print("Tên bệnh nhân không được để trống!")
        return

    # Nhập sinh hiệu hợp lệ
    hr_val   = input_valid_vital("Nhập nhịp tim HR: ", 0)
    temp_val = input_valid_vital("Nhập nhiệt độ TEMP: ", 36.4)

    # Ghép chuỗi và thêm vào danh sách
    new_record = "|".join([ma_er, ten_bn, "HR:" + hr_val, "TEMP:" + temp_val])
    patients.append(new_record)
    print("\nTiếp nhận ca cấp cứu mới thành công!")
    print(f"Sau khi chuẩn hóa, dữ liệu được lưu là:\n{new_record}")


def update_vitals(patients):
    print("--- CẬP NHẬT LẠI SINH HIỆU ---")

    # Nhập và tìm mã ER
    ma_er = input("Nhập mã ER cần cập nhật: ").strip().upper()
    index = find_patient_index(patients, ma_er)
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    # Tách chuỗi thành list để chỉnh sửa
    parts = patients[index].split("|")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Sinh hiệu hiện tại: {parts[2]} | {parts[3]}")
    print("Bạn muốn cập nhật:\n1. Nhịp tim HR\n2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        new_val = input_valid_vital("Nhập nhịp tim mới: ", 0)
        parts[2] = "HR:" + new_val
        patients[index] = "|".join(parts)
        print("Cập nhật nhịp tim thành công!")
    elif choice == "2":
        new_val = input_valid_vital("Nhập nhiệt độ mới: ", 36.4)
        parts[3] = "TEMP:" + new_val
        patients[index] = "|".join(parts)
        print("Cập nhật nhiệt độ thành công!")
    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    critical = []
    for record in patients:
        parts  = record.split("|")
        hr_val   = extract_vital_value(parts[2])
        temp_val = extract_vital_value(parts[3])
        if hr_val > 100 or temp_val >= 39.0:
            critical.append(parts)

    if len(critical) == 0:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
        return

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")
    for i in range(len(critical)):
        p        = critical[i]
        hr_val   = extract_vital_value(p[2])
        temp_val = extract_vital_value(p[3])
        print(f"{i + 1}. [{p[0]}] {p[1]:<18} | HR: {int(hr_val)} bpm | TEMP: {temp_val} °C | CẦN XỬ LÝ KHẨN CẤP")
    print("-" * 53)
    print(f"Tổng số ca nguy kịch: {len(critical)}")


def discharge_patient(patients):
    print("--- XUẤT VIỆN / CHUYỂN KHOA ---")

    # Nhập và kiểm tra mã ER
    ma_er = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()
    if ma_er == "":
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, ma_er)
    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    # Lấy tên trước khi xóa, rồi dùng pop() xóa khỏi list
    ten_bn = patients[index].split("|")[1]
    patients.pop(index)
    print(f"Đã chuyển khoa thành công cho bệnh nhân {ten_bn}!")


# ==================== VÒNG LẶP CHÍNH ====================

def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====
1. Bảng theo dõi bệnh nhân
2. Tiếp nhận ca cấp cứu mới
3. Cập nhật lại sinh hiệu
4. BÁO ĐỘNG ĐỎ - Lọc bệnh nhân nguy kịch
5. Xuất viện / Chuyển khoa
6. Thoát chương trình
=================================================""")

        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                display_dashboard(er_patients)
            case "2":
                admit_patient(er_patients)
            case "3":
                update_vitals(er_patients)
            case "4":
                trigger_red_alert(er_patients)
            case "5":
                discharge_patient(er_patients)
            case "6":
                print("Kết thúc ca trực. Hệ thống đóng. Chúc bác sĩ nghỉ ngơi tốt!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 6!")


main()