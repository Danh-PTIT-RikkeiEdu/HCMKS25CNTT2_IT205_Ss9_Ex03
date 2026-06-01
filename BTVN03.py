express_list = [];

while True:
    print("HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS");
    print("1. Hiển thị danh sách đơn hàng");
    print("2. Thêm đơn hàng mới");
    print("3. Xóa đơn hàng theo mã");
    print("4. Thoát chương trình");

    choice = input("Nhập lựa chọn của bạn: ");

    match choice:
        case "1":
            if express_list == []:
                print('Danh sách đơn hàng hiện đang trống.');
            else:
                print("Danh sách đơn hàng hiện tại:");
                for index, value in enumerate(express_list, start = 1):
                    print(f'{index}. {value}');
        
        case "2":
            add_order = input("Nhập mã đơn hàng mới: ");
            add_order = add_order.strip().upper();

            if not add_order.startswith("GE"):
                add_order = f'GE{add_order}';

            express_list.append(add_order);
            print(express_list);

        case "3":
            del_order = input("Nhập mã đơn cần xóa: ");

            if not del_order in express_list:
                print("Không tìm thấy đơn hàng để xóa");
            else:
                express_list.remove(del_order);
                print(f"Đã xóa thành công mã đơn {del_order}");
        case "4":
            print("Thoát chương trình")
            break;
        case _:
            print("Vui lòng nhập đúng lựa chọn!");