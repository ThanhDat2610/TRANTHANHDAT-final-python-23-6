from tabulate import tabulate
class Vehicle:
    def __init__(self, id, vehicle_name, license_plate, base_maintenace_fee, kilometers, cost_per_km):
        self.id = id
        self.vehicle_name = vehicle_name
        self.license_plate = license_plate
        self.base_maintenace_fee = base_maintenace_fee
        self.kilometers = kilometers
        self.cost_per_km = cost_per_km
        self.total_maintenace_cost = 0
        self.maintenace_type = ''

    def calculate_maintenace_cost(self):
        self.total_maintenace_cost = self.base_maintenace_fee + self.kilometers * self.cost_per_km
        return self.total_maintenace_cost
    
    def classify_maintenace(self):
        if self.total_maintenace_cost < 1000000:
            self.maintenace_type = "Thap"
        elif self.total_maintenace_cost<5000000:
            self.maintenace_type = "Trung binh"
        elif self.total_maintenace_cost<15000000:
            self.maintenace_type = "Cao"
        else:
            self.maintenace_type = "Rat cao"

class VehicleManager:
    def __init__(self):
        self.vehicles = []

    def check_id(self, id):
        for v in self.vehicles:
            if v.id == id:
                return v
            return False
    def add_vehicle(self):
        id = input("Nhap ma phuong tien muon them: ").strip()
        found = self.check_id(id)
        if found:
            print("Ma phuong tien da ton tai")
            return
        vehicle_name = input("Nhap ten phuong tien: ").strip()
        while True:
            exist = False
            license_plate = input("Nhap bien so xe: ").strip().upper()
            for v in self.vehicles:
                if license_plate == v.license_plate:
                    print("Bien so xe da ton tai!")
                    exist = True
            if not exist:
                break
        try:
            base_maintenace_fee = int(input("Nhap phi bao tri co dinh: "))
            kilometers =float(input("Nhap so kilomet da di: "))
            cost_per_km = int(input("Nhap chi phi/km: "))
        except ValueError:
            print("Gia tri khong hop le")
        new_vehicle = Vehicle(id, vehicle_name, license_plate, base_maintenace_fee, kilometers, cost_per_km)
        new_vehicle.calculate_maintenace_cost()
        new_vehicle.classify_maintenace()
        self.vehicles.append(new_vehicle)
        print('Thêm phương tiện thành công!')
    def show_all(self):
        if not self.vehicles:
            print("Khong co phuong tien")
            return
        data = []
        for v in self.vehicles:
            data.append([v.id, v.vehicle_name, v.license_plate, v.base_maintenace_fee, v.kilometers, v.cost_per_km, v.total_maintenace_cost, v.maintenace_type])
        headers = ("Mã phương tiện", "Tên phương tiện", "Biển số xe", "Phí bảo trì cố định", "Số km đã đi", "Chi phí/km", "Tổng chi phí bảo trì", "Phân loại chi phí")
        print(tabulate(data, headers))
    def update_vehicle(self):
        update_id = input("Nhap ma phuong tien ban muon cap nhat: ")
        found = self.check_id(update_id)
        if not found:
            print("Không tìm thấy phương tiện cần cập nhật!")
            return
        try:
            found.base_maintenace_fee = int(input("Nhap phi bao tri co dinh: "))
            found.kilometers =float(input("Nhap so kilomet da di: "))
            found.cost_per_km = int(input("Nhap chi phi/km: "))
        except ValueError:
            print("Gia tri khong hop le")
        found.calculate_maintenace_cost()
        found.classify_maintenace()
        print("Cập nhật phương tiện thành công!")
    def delete_vehicle(self):
        delete_id = input("Nhap ma phuong tien ban muon xoa: ").strip()
        found = self.check_id(delete_id)
        if not found:
            print("Không tìm thấy phương tiện cần xóa!")
            return
        confirm = input("Bạn có chắc muốn xóa phương tiện này không? (Y/N): ").strip().upper()
        if confirm == "Y":
            self.vehicles.remove(found)
        elif confirm == "N":
            print("Đã hủy thao tác xóa!")
            return
        else:
            print("Lựa chọn không hợp lệ")
            return
        print("Xóa phương tiện thành công!")
    def search_vehicle(self):
        search_name = input("Nhap phuong tien ban muon tim kiem: ").strip()
        data = []
        for v in self.vehicles:
            if search_name.lower() in v.vehicle_name.lower():
                data.append([v.id, v.vehicle_name, v.license_plate, v.base_maintenace_fee, v.kilometers, v.cost_per_km, v.total_maintenace_cost, v.maintenace_type])
        headers = ("Mã phương tiện", "Tên phương tiện", "Biển số xe", "Phí bảo trì cố định", "Số km đã đi", "Chi phí/km", "Tổng chi phí bảo trì", "Phân loại chi phí")
        print(tabulate(data, headers))





def main():
    manager = VehicleManager()
    while True:
        choice = input("""================ MENU ================
1. Hiển thị danh sách phương tiện
2. Thêm phương tiện mới
3. Cập nhật phương tiện
4. Xóa phương tiện
5. Tìm kiếm phương tiện
6. Thoát
=====================================
Nhập lựa chọn của bạn:
""")
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_vehicle()
            case '3':
                manager.update_vehicle()
            case '4':
                manager.delete_vehicle()
            case '5':
                manager.search_vehicle()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý phương tiện!")
                break
            case _:
                print("Lua chon khong hop le")

main()