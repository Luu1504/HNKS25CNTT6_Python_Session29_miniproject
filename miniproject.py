import abc
import logging

# Cấu hình logging doanh nghiệp
logging.basicConfig(level=logging.ERROR, format='%(message)s')

# ==========================================
# PHẦN 1: THIẾT KẾ KIẾN TRÚC LỚP (OOP & MRO)
# ==========================================

class BaseDevice(abc.ABC):
    factory_name = "Rikkei Smart Factory"
    base_maintenance_cost = 1000000

    def __init__(self, device_code, device_name, **kwargs):
        if not self.validate_device_code(device_code):
            raise ValueError("ERR-IOT-01")
        self._device_code = device_code
        self.device_name = device_name
        self.__operating_hours = 0.0
        super().__init__(**kwargs)

    @property
    def device_code(self):
        return self._device_code

    @property
    def device_name(self):
        return self._device_name

    @device_name.setter
    def device_name(self, value):
        # Tự động chuẩn hóa: In hoa và xóa khoảng trắng thừa
        self._device_name = " ".join(value.split()).upper()

    @property
    def operating_hours(self):
        return self.__operating_hours

    def add_hours(self, hours):
        if not isinstance(hours, (int, float)) or hours <= 0:
            raise ValueError("ERR-IOT-03")
        self.__operating_hours += hours

    @staticmethod
    def validate_device_code(device_code):
        return len(device_code) == 10 and device_code[0].isalpha()

    @classmethod
    def update_maintenance_cost(cls, new_cost):
        cls.base_maintenance_cost = new_cost

    @abc.abstractmethod
    def track_performance(self):
        """Phương thức đa hình để cập nhật chỉ số riêng biệt"""
        pass

    @abc.abstractmethod
    def run_diagnostic(self):
        """Phương thức đa hình để chẩn đoán trạng thái"""
        pass

    def __add__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError("ERR-IOT-04")
        return self.operating_hours + other.operating_hours

    def __lt__(self, other):
        if not isinstance(other, BaseDevice):
            raise TypeError("ERR-IOT-04")
        return self.operating_hours < other.operating_hours


class ProductionRobot(BaseDevice):
    def __init__(self, completed_products=0, **kwargs):
        self.completed_products = completed_products
        super().__init__(**kwargs)

    def track_performance(self):
        try:
            h = float(input("Nhập số giờ chạy mới phát sinh: "))
            p = int(input("Nhập số lượng sản phẩm hoàn thành mới bổ sung: "))
            if h <= 0 or p <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("ERR-IOT-03")
        
        self.add_hours(h)
        self.completed_products += p
        oee = (self.completed_products / (self.operating_hours * 100)) * 100 if self.operating_hours > 0 else 0
        
        print("[Thành công]: Đã cập nhật số liệu vận hành.")
        print(f"Tổng số giờ chạy tích lũy: {self.operating_hours} giờ.")
        print(f"Chỉ số hiệu suất thiết bị tổng thể (OEE): {oee:.1f}%")

    def run_diagnostic(self):
        if self.completed_products > 10000:
            print("[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")
            print(f"Kết quả chẩn đoán: Cảnh báo: Sản lượng ({self.completed_products}) vượt ngưỡng bảo dưỡng 10,000!")
            print(f"Định mức chi phí bảo trì hệ thống dự kiến: {self.base_maintenance_cost:,} VND")
        else:
            print("[Hệ thống]: Trạng thái robot sản xuất hoạt động ổn định.")


class ThermalSensor(BaseDevice):
    def __init__(self, current_temperature=0.0, safety_threshold=80.0, **kwargs):
        self.current_temperature = current_temperature
        self.safety_threshold = safety_threshold
        super().__init__(**kwargs)

    def track_performance(self):
        try:
            h = float(input("Nhập số giờ chạy mới phát sinh: "))
            t = float(input("Nhập nhiệt độ đo lường hiện tại: "))
            if h <= 0 or t <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("ERR-IOT-03")

        self.add_hours(h)
        self.current_temperature = t
        
        print("[Thành công]: Đã cập nhật số liệu vận hành.")
        print(f"Tổng số giờ chạy tích lũy: {self.operating_hours} giờ.")
        print(f"Biên độ nhiệt ghi nhận: {self.current_temperature} độ C")

    def run_diagnostic(self):
        if self.current_temperature > self.safety_threshold:
            print("[Cảnh báo hệ thống]: Thiết bị phát hiện trạng thái bất thường!")
            print(f"Kết quả chẩn đoán: Nguy hiểm: Vượt ngưỡng nhiệt! (Nhiệt độ hiện tại: {self.current_temperature} độ C / Ngưỡng an toàn: {self.safety_threshold} độ C)")
            print(f"Định mức chi phí bảo trì hệ thống dự kiến: {self.base_maintenance_cost:,} VND")
        else:
            print("[Hệ thống]: Trạng thái nhiệt độ nằm trong mức an toàn.")


class HybridSmartActuator(ProductionRobot, ThermalSensor):
    def __init__(self, device_code, device_name):
        # MRO: HybridSmartActuator -> ProductionRobot -> ThermalSensor -> BaseDevice -> object
        super().__init__(device_code=device_code, device_name=device_name)

    def track_performance(self):
        try:
            h = float(input("Nhập số giờ chạy mới phát sinh: "))
            p = int(input("Nhập số lượng sản phẩm hoàn thành mới bổ sung: "))
            t = float(input("Nhập nhiệt độ đo lường hiện tại: "))
            if h <= 0 or p <= 0 or t <= 0:
                raise ValueError
        except ValueError:
            raise ValueError("ERR-IOT-03")

        self.add_hours(h)
        self.completed_products += p
        self.current_temperature = t
        
        oee = (self.completed_products / (self.operating_hours * 100)) * 100 if self.operating_hours > 0 else 0
        print("[Thành công]: Đã cập nhật số liệu vận hành hệ thống lai.")
        print(f"Tổng số giờ chạy tích lũy: {self.operating_hours} giờ.")
        print(f"Chỉ số hiệu suất OEE: {oee:.1f}% | Nhiệt độ hiện tại: {self.current_temperature} độ C")

    def run_diagnostic(self):
        # Thực thi lần lượt cơ chế kiểm tra của cả 2 lớp cha
        ProductionRobot.run_diagnostic(self)
        ThermalSensor.run_diagnostic(self)

# ==========================================
# PHẦN 2: CÁC CỔNG NGOẠI VI (DUCK TYPING)
# ==========================================

class MQTTEngineGateway:
    def process_stream(self, device):
        print("[Hệ thống MQTT Engine]: Đang khởi tạo băng thông kết nối dữ liệu IoT...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(f"Dữ liệu của thiết bị {device.device_code} đã được đóng gói và xuất chuỗi luồng qua MQTT thành công.")

class ERPReportGateway:
    def process_stream(self, device):
        print("[Hệ thống ERP]: Đang khởi tạo kết nối phân hệ quản trị...")
        print("Xác thực cổng ngoại vi bằng Duck Typing thành công!")
        print(f"Dữ liệu của thiết bị {device.device_code} đã được đồng bộ vào kho dữ liệu ERP.")

def export_telemetry_data(data_gateway, device_object):
    if not hasattr(data_gateway, 'process_stream'):
        raise AttributeError("ERR-IOT-05")
    data_gateway.process_stream(device_object)


# ==========================================
# PHẦN 3: ĐIỀU PHỐI GIAO DIỆN CLI & BẪY LỖI
# ==========================================

def print_error(error_code):
    error_dict = {
        "ERR-IOT-01": "[Lỗi] (ERR-IOT-01): Mã thiết bị không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng tiền tố quy định.",
        "ERR-IOT-02": "[Lỗi] (ERR-IOT-02): Thao tác bị từ chối! Hệ thống chưa có thông tin thiết bị hoạt động.",
        "ERR-IOT-03": "[Lỗi] (ERR-IOT-03): Định dạng dữ liệu sai! Giá trị nhập vào phải là số lớn hơn 0.",
        "ERR-IOT-04": "[Lỗi] (ERR-IOT-04): Lỗi kiểu dữ liệu! Không thể thực hiện toán tử với đối tượng ngoài hệ thống.",
        "ERR-IOT-05": "[Lỗi] (ERR-IOT-05): Xung đột kiến trúc! Không thể xuất dữ liệu do cấu hình cổng ngoại vi không tương thích.",
        "ERR-IOT-06": "[Lỗi] (ERR-IOT-06): Lựa chọn không hợp lệ! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 7."
    }
    logging.error(error_dict.get(error_code, f"[Lỗi]: Ngoại lệ không xác định {error_code}"))


def main():
    devices_list = []
    current_device = None

    while True:
        print("\n=== RIKKEI SMART FACTORY IOT SIMULATOR ===")
        print("1. Đăng ký & Khởi tạo thiết bị IoT mới")
        print("2. Xem thông tin thiết bị & Thứ tự kế thừa (MRO)")
        print("3. Check-in giờ vận hành & Cập nhật chỉ số hiệu suất")
        print("4. Thực thi quy trình tự chẩn đoán kỹ thuật")
        print("5. Cộng gộp thời gian tải & So sánh hao mòn")
        print("6. Xuất dữ liệu vận hành ra Cổng ngoại vi")
        print("7. Thoát chương trình")
        
        try:
            choice = input("Chọn chức năng (1-7): ")
            if choice not in [str(i) for i in range(1, 8)]:
                raise KeyError("ERR-IOT-06")

            # Chức năng 1
            if choice == '1':
                print("--- ĐĂNG KÝ THIẾT BỊ IOT MỚI ---")
                print("1. Production Robot (Robot sản xuất lắp ráp)")
                print("2. Thermal Sensor (Cảm biến nhiệt độ)")
                print("3. Hybrid Smart Actuator (Thiết bị truyền động lai)")
                type_choice = input("Chọn phân loại thiết bị (1-3): ")
                
                dev_code = input("Nhập mã thiết bị 10 ký tự: ")
                dev_name = input("Nhập tên thiết bị: ")

                if type_choice == '1':
                    new_dev = ProductionRobot(device_code=dev_code, device_name=dev_name)
                    print("[Thành công]: Đăng ký Robot sản xuất thành công!")
                elif type_choice == '2':
                    new_dev = ThermalSensor(device_code=dev_code, device_name=dev_name)
                    print("[Thành công]: Đăng ký Cảm biến nhiệt độ thành công!")
                elif type_choice == '3':
                    new_dev = HybridSmartActuator(device_code=dev_code, device_name=dev_name)
                    print("[Thành công]: Đăng ký Thiết bị truyền động lai thành công!")
                else:
                    raise KeyError("ERR-IOT-06")
                
                print(f"Tên thiết bị (đã chuẩn hóa): {new_dev.device_name}")
                devices_list.append(new_dev)
                current_device = new_dev

            # Bẫy lỗi thao tác rỗng (áp dụng cho từ menu 2 đến 6)
            if choice in ['2', '3', '4', '5', '6'] and current_device is None:
                raise ValueError("ERR-IOT-02")

            # Chức năng 2
            if choice == '2':
                print("--- THÔNG TIN THIẾT BỊ HIỆN TẠI ---")
                print(f"Loại thiết bị: {current_device.__class__.__name__}")
                print(f"Nhà máy: {current_device.factory_name}")
                print(f"Mã thiết bị: {current_device.device_code}")
                print(f"Tên thiết bị: {current_device.device_name}")
                print(f"Số giờ vận hành: {current_device.operating_hours} giờ")
                
                if hasattr(current_device, 'completed_products'):
                    print(f"Sản phẩm hoàn thành: {current_device.completed_products} sản phẩm")
                if hasattr(current_device, 'current_temperature'):
                    print(f"Nhiệt độ hiện tại: {current_device.current_temperature} độ C")
                
                mro_path = " -> ".join([cls.__name__ for cls in current_device.__class__.__mro__])
                print(f"[Hệ thống MRO]: {mro_path}")

            # Chức năng 3
            elif choice == '3':
                print("--- GHI NHẬN SỐ LIỆU VẬN HÀNH ---")
                current_device.track_performance() # Gọi hàm đa hình

            # Chức năng 4
            elif choice == '4':
                print("--- QUY TRÌNH TỰ CHẨN ĐOÁN LỖI KỸ THUẬT ---")
                current_device.run_diagnostic() # Gọi hàm đa hình

            # Chức năng 5
            elif choice == '5':
                print("--- KIỂM KÊ & SO SÁNH TẢI (OPERATOR OVERLOADING) ---")
                print(f"Thiết bị hiện tại (A): {current_device.device_code} (Số giờ chạy: {current_device.operating_hours} giờ)")
                if len(devices_list) < 2:
                    print("Lưu ý: Hệ thống cần ít nhất 2 thiết bị để so sánh. Bạn hãy đăng ký thêm thiết bị ở Chức năng 1.")
                    continue
                
                print("Danh sách thiết bị có sẵn:")
                for d in devices_list:
                    if d != current_device:
                        print(f" - {d.device_code} ({d.device_name})")
                        
                target_code = input("Chọn mã thiết bị đối ứng (B) từ danh sách: ")
                target_dev = next((d for d in devices_list if d.device_code == target_code), None)
                
                if not target_dev:
                    print("[Lỗi]: Không tìm thấy mã thiết bị khớp trong danh sách!")
                    continue
                
                # Vận dụng Operator Overloading __lt__ và __add__
                try:
                    if current_device < target_dev:
                        print("[Kết quả So sánh (__lt__)]: Hao mòn (số giờ chạy) của thiết bị A ÍT HƠN thiết bị B.")
                    else:
                        print("[Kết quả So sánh (__lt__)]: Hao mòn (số giờ chạy) của thiết bị A LỚN HƠN HOẶC BẰNG thiết bị B.")
                        
                    total_hours = current_device + target_dev
                    print(f"[Kết quả Tổng hợp (__add__)]: Tổng thời gian tải vận hành của cả 2 thiết bị là: {total_hours} giờ.")
                except TypeError:
                    raise TypeError("ERR-IOT-04")

            # Chức năng 6
            elif choice == '6':
                print("--- XUẤT DỮ LIỆU VẬN HÀNH RA CỔNG NGOẠI VI ---")
                print("1. Xuất dữ liệu qua cổng MQTT (Cloud Stream)")
                print("2. Đồng bộ số liệu vào hệ thống quản trị ERP")
                gw_choice = input("Chọn cổng kết nối ngoại vi (1-2): ")
                
                try:
                    if gw_choice == '1':
                        gateway = MQTTEngineGateway()
                    elif gw_choice == '2':
                        gateway = ERPReportGateway()
                    else:
                        # Giả lập lỗi cấu hình ngoại vi không tương thích để chứng minh ERR-IOT-05
                        gateway = "Invalid_Gateway_String" 
                        
                    export_telemetry_data(gateway, current_device)
                except AttributeError:
                    raise AttributeError("ERR-IOT-05")

            # Chức năng 7
            elif choice == '7':
                print("Cảm ơn bạn đã sử dụng hệ thống Quản lý Thiết bị Rikkei Smart Factory IoT Pro!")
                break

        except ValueError as ve:
            print_error(str(ve))
        except TypeError as te:
            print_error(str(te))
        except AttributeError as ae:
            print_error(str(ae))
        except KeyError as ke:
            # Loại bỏ dấu ngoặc kép bọc quanh chuỗi khi raise KeyError
            print_error(str(ke).strip("'"))
        except Exception:
            logging.error("[Lỗi]: Hệ thống xảy ra sự cố ngoài dự kiến.")

if __name__ == "__main__":
    main()