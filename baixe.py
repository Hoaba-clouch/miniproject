cars = []
next_id = 1

while True:
    print('==================================')
    print("  QUẢN LÍ BÃI XE - SMAR PARKING")
    print('==================================')
    
    print("1. Thêm xe mới vào bãi  ")
    print("2. Hiển thị danh sách xe trong bãi ")
    print("3. Xóa xe khỏi bãi(khi xe ra) ")
    print("0. Thoát chương trình")
    print('==================================')
    choice = input("Nhập lựa chọn: ")
    

    if choice == "0":
        print("Thoát chương trình!")
        break
    if choice == "1":
        while True:
            car_type = input("Nhập loại xe: ").strip()
            if car_type != "":
                break
            print("Loại xe không được để trống!")

        while True:
            owner = input("Nhập tên chủ xe: ").strip()
            if owner != "":
                break
            print("Chủ xe không được để trống!")

        car = {
            "id": next_id,
            "type": car_type,
            "owner": owner
        }

        cars.append(car)
        print("Đã thêm xe thành công!")

        next_id += 1

    elif choice == "2":
        if len(cars) == 0:
            print("Bãi xe hiện đang trống!")
        else:
         
            print(f"{'ID':<5}| {'Loại Xe':<20}|{'Chủ xe':<20}")
            print("-" * 45)

            for car in cars:
                print(f"{car["id"]:<5} {car["type"]:<20} {car["owner"]:<20}")

    elif choice == "3":
        while True:
            delete_text = input("Nhập ID xe cần xóa: ")
            if not delete_text.isdigit:
                print("Mời bạn nhập id là một số nguyên dương")
            delete_id = int(delete_text)
            # if delete_id < 0:
            #     print(" Mời bạn nhập 1 ID là 1 số lớn hơn 0")
            break
            
        is_find = False

        for car in cars:
            if car["id"] == delete_id:
                cars.remove(car)
                print(f"Đã xóa xe ID {delete_id} thành công!")
                is_find = True
                break

        if is_find == False:
                print("Không tìm thấy xe để xóa!")   

    else:
        print("Lựa chọn không hợp lệ!")