class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print(f"Đã thêm Profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói {new_plan}")

    def display_info(self):
        print("\n--- ACCOUNT INFORMATION ---")
        print(f"Platform : {NetflixAccount.platform_name}")
        print(f"Email    : {self.email}")
        print(f"Password : {self.password}")
        print(f"Plan     : {self.plan}")

        if self.profiles:
            print("Profiles :")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"  {index}. {profile}")
        else:
            print("Profiles : No profiles")


current_account = None

while True:
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix")
    print("6. Thoát chương trình")
    print("===================================")

    choice = input("Chọn chức năng (1-6): ")

    match choice:
        case "1":
            print("\n--- REGISTER ACCOUNT ---")

            while True:
                email = input("Nhập Email: ")

                if NetflixAccount.validate_email(email):
                    break

                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")

            account = NetflixAccount(email)

            while True:
                try:
                    password = input("Nhập mật khẩu: ")
                    account.password = password
                    break
                except ValueError as error:
                    print(error)

            current_account = account

            print("Đăng ký tài khoản thành công!")

        case "2":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            else:
                current_account.display_info()

        case "3":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue

            print("\n--- ADD PROFILE ---")

            profile_name = input("Nhập tên Profile: ").strip()

            if profile_name == "":
                print("Tên Profile không được để trống")
            else:
                current_account.add_profile(profile_name)

        case "4":
            if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                continue

            print("\n--- UPGRADE PLAN ---")
            print("1. Basic")
            print("2. Standard")
            print("3. Premium")

            plan_choice = input("Chọn gói cước: ")

            match plan_choice:
                case "1":
                    current_account.upgrade_plan("Basic")
                case "2":
                    current_account.upgrade_plan("Standard")
                case "3":
                    current_account.upgrade_plan("Premium")
                case _:
                    print("Lựa chọn không hợp lệ")

        case "5":
            print("\n--- UPDATE NETFLIX POLICY ---")

            while True:
                try:
                    new_limit = int(input("Nhập giới hạn Profile mới: "))

                    if new_limit <= 0:
                        print("Giới hạn phải lớn hơn 0")
                        continue

                    NetflixAccount.update_max_profiles(new_limit)

                    print(
                        f"Đã cập nhật giới hạn Profile toàn hệ thống thành {new_limit}"
                    )
                    break

                except ValueError:
                    print("Vui lòng nhập số nguyên hợp lệ")

        case "6":
            print("Cảm ơn bạn đã sử dụng Netflix Account Manager!")
            break

        case _:
            print("Vui lòng chọn từ 1 đến 6")