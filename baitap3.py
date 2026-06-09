"""
HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI
"""

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]


def show_menu():
    """Hiển thị menu chính"""
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
    print("1. Hiển thị danh sách bệnh nhân")
    print("2. Tiếp nhận bệnh nhân mới")
    print("3. Cập nhật chẩn đoán bệnh theo mã BN")
    print("4. Tìm kiếm và thống kê theo tên bệnh")
    print("5. Thoát chương trình")
    print("===========================================")


def validate_gender(gender_input):
    """Kiểm tra giới tính hợp lệ"""
    gender = gender_input.strip().lower()
    return gender == "nam" or gender == "nu"


def find_patient_index(patient_list, patient_id):
    """Tìm vị trí bệnh nhân theo mã"""
    patient_id = patient_id.strip().upper()

    for i in range(len(patient_list)):
        if patient_list[i][0] == patient_id:
            return i

    return -1


def display_patients(patient_list):
    """Hiển thị danh sách bệnh nhân"""

    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for i in range(len(patient_list)):
        print(
            f"{i+1}. Mã: {patient_list[i][0]} | "
            f"Tên: {patient_list[i][1]} | "
            f"Giới tính: {patient_list[i][2]} | "
            f"Bệnh: {patient_list[i][3]}"
        )


def add_patient(patient_list):
    """Thêm bệnh nhân mới"""

    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender = input("Nhập giới tính Nam/Nu: ").strip().lower()

        if validate_gender(gender):
            gender = gender.capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    patient = [
        patient_id,
        name,
        gender,
        disease
    ]

    patient_list.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")


def update_diagnosis(patient_list):
    """Cập nhật chẩn đoán"""

    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print("Tìm thấy bệnh nhân:", patient_list[index][1])
    print("Chẩn đoán hiện tại:", patient_list[index][3])

    disease = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = disease

    print("Cập nhật chẩn đoán bệnh thành công!")


def search_by_disease(patient_list):
    """Tìm kiếm theo tên bệnh"""

    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    print("Kết quả tìm kiếm:")

    count = 0

    for patient in patient_list:

        if keyword.lower() in patient[3].lower():
            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print()
    print(
        f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'."
    )


while True:

    show_menu()

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:

        case "1":
            display_patients(patients)

        case "2":
            add_patient(patients)

        case "3":
            update_diagnosis(patients)

        case "4":
            search_by_disease(patients)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")