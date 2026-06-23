from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        self.emp_code = emp_code
        self.full_name = full_name
        self.__working_hours = 0

    @property
    def full_name(self):
        return self.__full_name

    @full_name.setter
    def full_name(self, value):
        self.__full_name = " ".join(value.strip().upper().split())

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.__working_hours += hours

    @staticmethod
    def validate_employee_code(emp_code):
        return emp_code.startswith("RKE") and len(emp_code) == 10

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        if new_rate > 0:
            cls.base_salary_rate = new_rate

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours



class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.kpi_progress = 0

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.kpi_progress = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )

        self.revenue_generated += progress



class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công "
            f"{amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công "
            f"{amount:,.0f} VND tới nhân sự {employee.emp_code}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ "
            "hoặc chưa được liên kết liên thông kỹ thuật"
        )



employees = []
current_employee = None


def recruit_employee():
    global current_employee

    print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
    print("1. Lecturer")
    print("2. Admission Staff")
    print("3. Hybrid Manager")

    choice = input("Chọn loại nhân sự (1-3): ")

    emp_code = input("Nhập mã nhân sự 10 ký tự: ")

    if not BaseEmployee.validate_employee_code(emp_code):
        print("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        return

    full_name = input("Nhập họ và tên: ")

    match choice:
        case "1":
            current_employee = Lecturer(emp_code, full_name)
            print("Tuyển dụng Giảng viên thành công!")

        case "2":
            current_employee = AdmissionStaff(emp_code, full_name)
            print("Tuyển dụng Nhân viên Tuyển sinh thành công!")

        case "3":
            current_employee = HybridManager(emp_code, full_name)
            print("Tuyển dụng Hybrid Manager thành công!")

        case _:
            print("Lựa chọn không hợp lệ.")
            return

    employees.append(current_employee)

    print("Tên nhân sự:", current_employee.full_name)


def show_information():
    global current_employee

    if current_employee is None:
        print("Chưa có nhân sự.")
        return

    print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
    print("Loại:", type(current_employee).__name__)
    print("Tổ chức:", current_employee.company_name)
    print("Mã:", current_employee.emp_code)
    print("Tên:", current_employee.full_name)
    print("Giờ làm:", current_employee.working_hours)

    if isinstance(current_employee, Lecturer):
        print("Số ca dạy:", current_employee.teaching_slots)

    if isinstance(current_employee, AdmissionStaff):
        print(
            "Doanh số:",
            f"{current_employee.revenue_generated:,.0f} VND"
        )

    print("\nMRO:")
    for cls in current_employee.__class__.mro():
        print(cls.__name__)


def update_performance():
    global current_employee

    if current_employee is None:
        print("Chưa có nhân sự.")
        return

    print("1. Ghi nhận đứng lớp")
    print("2. Cập nhật KPI")

    choice = input("Chọn: ")

    try:
        if choice == "1":
            if isinstance(current_employee, (Lecturer, HybridManager)):
                current_employee.conduct_class()
                print("Ghi nhận thành công.")
            else:
                print("Chỉ dành cho Giảng viên hoặc Hybrid.")

        elif choice == "2":
            value = float(input("Nhập giá trị KPI/doanh số: "))
            current_employee.update_kpi(value)
            print("Cập nhật thành công.")

    except ValueError as e:
        print(e)


def calculate_payroll():
    global current_employee

    if current_employee is None:
        print("Chưa có nhân sự.")
        return

    salary = current_employee.calculate_salary()

    print("\n--- CHI TIẾT LƯƠNG ---")
    print("Nhân sự:", current_employee.full_name)
    print("Tổng lương:", f"{salary:,.0f} VND")


def compare_employee():
    global current_employee

    if current_employee is None:
        print("Chưa có nhân sự.")
        return

    if len(employees) < 2:
        print("Cần tối thiểu 2 nhân sự.")
        return

    for index, emp in enumerate(employees):
        print(
            f"{index}. {emp.full_name} - {emp.working_hours} giờ"
        )

    idx = int(input("Chọn nhân sự đối ứng: "))

    other = employees[idx]

    try:
        if current_employee < other:
            print("A ít giờ hơn B")
        else:
            print("A không ít giờ hơn B")

        print("Tổng giờ:", current_employee + other)

    except TypeError:
        print("Dữ liệu không hợp lệ")


def payroll_gateway():
    global current_employee

    if current_employee is None:
        print("Chưa có nhân sự.")
        return

    print("1. Vietcombank")
    print("2. Techcombank")

    choice = input("Chọn ngân hàng: ")

    amount = float(input("Nhập số tiền giải ngân: "))

    match choice:
        case "1":
            service = VietcombankCorporateService()
        case "2":
            service = TechcombankCorporateService()
        case _:
            service = object()

    execute_payroll(service, current_employee, amount)



while True:
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới")
    print("2. Xem thông tin & MRO")
    print("3. Ghi nhận công nhật & KPI")
    print("4. Tính lương")
    print("5. Overloading")
    print("6. Giải ngân lương")
    print("7. Thoát")

    choice = input("Chọn chức năng (1-7): ")

    match choice:
        case "1":
            recruit_employee()

        case "2":
            show_information()

        case "3":
            update_performance()

        case "4":
            calculate_payroll()

        case "5":
            compare_employee()

        case "6":
            payroll_gateway()

        case "7":
            print("Cảm ơn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ.")