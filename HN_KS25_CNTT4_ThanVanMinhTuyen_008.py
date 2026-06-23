class Vehicle:
    def __init__(self,id,vehicle_name,license_plate,base_maintenance_fee,kilometers,cost_per_km):
        self.id=id
        self.vehicle_name=vehicle_name
        self.license_plate=license_plate
        self.base_maintenance_fee=base_maintenance_fee
        self.kilometers=kilometers
        self.cost_per_km=cost_per_km
        self.total_maintenance_cost=0
        self.maintenance_type =""
    def calculate_maintenance_cost(self):
        self.total_maintenance_cost = self.base_maintenance_fee  +(self.kilometers * self.cost_per_km)

    def classify_maintenance(self):
        if self.total_maintenance_cost < 1000000:
                self.maintenance_type="Thấp"
        elif self.total_maintenance_cost < 5000000:
                self.maintenance_type="Trung bình"
        elif self.total_maintenance_cost < 15000000:
                self.maintenance_type="Cao"
        else:
                self.maintenance_type="Rất cao"

class VehicleManager:
    def __init__(self):
        self.vehicles = []

    def _find_vehicle_by_id(self,vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.id == vehicle_id:
                return vehicle
        return None
    
    def _find_vehicle_by_listance(self,vehicle_id):
        for vehicle in self.vehicles:
            if vehicle.license_plate == vehicle_id:
                return vehicle
        return None

    def add_vehicle(self):
        print("=== Thêm phương tiện mới ===")
        v_id = input("Nhập vào mã phương tiện: ").strip().upper()

        if not v_id:
            print("Không để trống mã phương tiện")
            return
        
        if self._find_vehicle_by_id(v_id) is not None:
            print("Mã phương tiện không được trùng")
            return
        
        v_name = input("Nhập vào tên phương tiện: ").strip().upper()
        if not v_name:
            print("Tên phương tiện không được rỗng")
            return
        
        v_license_plate=input("Nhập vào biển số xe: ").strip().upper()
        if not v_license_plate:
            print("Biển số xe không được rỗng")
            return
        
        if self._find_vehicle_by_listance(v_license_plate) is not None:
            print("Biển số xe không được trùng")
            return        
        v_base_maintenance_fee=input_number("Nhập phí bảo trì cố định: ","Phí bảo trì cố định phải là số hợp lệ")
        if v_base_maintenance_fee is None:
            return
        v_kilometers=input_number("Nhập vào số km đã đi: ","Số km đã đi phải là số hợp lệ")
        if v_kilometers is None:
            return
        v_cost_per_km = input_number("Nhập vào chi phí bảo trì mỗi km: ","Chi phí bảo trì mỗi km phải là số hợp lệ")
        if v_cost_per_km is None:
            return
        
        new_vehicle =Vehicle(v_id,v_name,v_license_plate,v_base_maintenance_fee,v_kilometers,v_cost_per_km)
        new_vehicle.calculate_maintenance_cost()
        new_vehicle.classify_maintenance()
        self.vehicles.append(new_vehicle)
        print("Thêm phương tiện thành công!")
    def show_all(self):
        if not  self.vehicles:
            print("Danh sách phương tiện đang rỗng!")
            return
        
        print("=== Hiển thị danh sách phương tiện  ===")
        print(f"{"Mã phương tiện":<14} | {"Tên phương tiện":<25} | {"Biển số xe":<12} | {"Phí bảo trì cố định":<20} | {"Số km đã đi":<12} | {"Chi phí/km":<12} | {"Tổng chi phí":<14} | {"Phân loại chi phí"}")
        print("-"*130)
        for vehicle in self.vehicles:
             print(f"{vehicle.id:<14} | {vehicle.vehicle_name:<25} | {vehicle.license_plate :<12} | {vehicle.base_maintenance_fee:<20,.0f} | {vehicle.kilometers:<12,.0f} | {vehicle.cost_per_km:<12,.0f} | {vehicle.total_maintenance_cost:<14,.0f} | {vehicle.maintenance_type }")
        print("-"*130)
        
    def update_vehicle(self):
        print("===  Cập nhật phương tiện ===")
        update_id= input("Nhập mã phương tiện cần cập nhật: ").strip().upper()

        vehicle = self._find_vehicle_by_id(update_id)
        if vehicle is None:
            print("Không tìm thấy phương tiện cần cập nhật!")
            return
        v_base_maintenance_fee=input_number("Nhập phí bảo trì cố định: ","Phí bảo trì cố định phải là số hợp lệ")
        if v_base_maintenance_fee is None:
            return
        v_kilometers=input_number("Nhập vào số km đã đi: ","Số km đã đi phải là số hợp lệ")
        if v_kilometers is None:
            return
        v_cost_per_km = input_number("Nhập vào chi phí bảo trì mỗi km: ","Chi phí bảo trì mỗi km phải là số hợp lệ")
        if v_cost_per_km is None:
            return
        
        vehicle.base_maintenance_fee=v_base_maintenance_fee
        vehicle.kilometers=v_kilometers
        vehicle.cost_per_km=v_cost_per_km

        vehicle.calculate_maintenance_cost()
        vehicle.classify_maintenance()
        print("Cập nhật phương tiện thành công!")

    def delete_vehicle(self):
        print("=== Xóa phương tiện ===")
        del_id =input("Nhập mã phương tiện cần xóa: ").strip().upper()

        vehicle = self._find_vehicle_by_id(del_id)
        if vehicle is None:
            print("Không tìm thấy phương tiện cần xóa!")
            return
        confirm = input("Bạn có chắc muốn xóa phương tiện này không? (Y/N): ").strip().lower()
        if confirm == "y":
            self.vehicles.remove(vehicle)
            print("Xóa phương tiện thành công!")
        elif confirm =="n":
            print("Đã hủy thao tác xóa!")
            return
        else:
            print("lựa chọn không hợp lệ")
    def search_vehicle(self):
        print("=== Tìm kiếm phương tiện ===")
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().upper()

        if not keyword:
            print("Vui lòng không bỏ trống")
            return
        
        vehicle_table =[]
        for vehicle_t in self.vehicles:
            if keyword in vehicle_t.vehicle_name.upper():
                vehicle_table.append(vehicle_t)
        if len(vehicle_table) == 0:
            print(" Không tìm thấy phương tiện phù hợp!")
            return
        for vehicle in vehicle_table:
             print(f"{vehicle.id:<10} | {vehicle.vehicle_name:<25} | {vehicle.license_plate :<12} | {vehicle.base_maintenance_fee:<14,.0f} | {vehicle.kilometers:<12,.0f} | {vehicle.cost_per_km:<12,.0f} | {vehicle.total_maintenance_cost:<14,.0f} | {vehicle.maintenance_type }")
# Ham validate
def input_number(message,name_error):
    try:
        value = float(input(message).strip())
        if value < 0:
            print("Các giá trị số không được âm")
            return
        return value
    except ValueError:
        print(name_error)

def main():
    vehicle = VehicleManager()
    while True:
        choice = input(""" ================ MENU ================
1. Hiển thị danh sách phương tiện
2. Thêm phương tiện mới
3. Cập nhật phương tiện
4. Xóa phương tiện
5. Tìm kiếm phương tiện
6. Thoát
=====================================
Nhập lựa chọn của bạn: """)
        match choice:
            case "1":
                vehicle.show_all()
            case "2":
                vehicle.add_vehicle()
            case "3":
                vehicle.update_vehicle()
            case "4":
                vehicle.delete_vehicle()
            case "5":
                vehicle.search_vehicle()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý phương tiện!")
                break
            case _:
                print("Vui lòng chọn từ chức năng từ 1 đến 6")

if __name__=="__main__":
    main()
