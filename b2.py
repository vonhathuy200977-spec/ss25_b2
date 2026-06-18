import re


class NetflixAccount:

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email: str):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self) -> str:
        return "********"

    @password.setter
    def password(self, new_password: str) -> None:
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self) -> str:
        return self.__plan

    @staticmethod
    def validate_email(email: str) -> bool:
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit: int) -> None:
        cls.max_profiles = new_limit

    def add_profile(self, profile_name: str) -> None:
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print(
                f"Đã đạt giới hạn số lượng Profile trên tài khoản này "
                f"({NetflixAccount.max_profiles} profiles)."
            )
            return

        self.profiles.append(profile_name)
        print(f"Đã thêm profile '{profile_name}' thành công.")

    def upgrade_plan(self, new_plan: str) -> None:
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nâng cấp lên gói {new_plan} thành công.")
        else:
            print("Gói cước không hợp lệ!")

    def display_info(self) -> None:
        print("\n--- THÔNG TIN TÀI KHOẢN NETFLIX ---")
        print(f"Email: {self.email}")
        print(f"Password: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(
            f"Danh sách Profile: "
            f"{', '.join(self.profiles) if self.profiles else 'Trống'}"
        )


def display_menu() -> None:
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Đăng ký tài khoản mới")
    print("2. Xem thông tin tài khoản")
    print("3. Thêm người xem")
    print("4. Nâng cấp gói cước")
    print("5. Cập nhật chính sách Netflix (Admin)")
    print("6. Thoát chương trình")
    print("===================================")


def main() -> None:
    current_account = None

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                email = input("Nhập Email: ").strip()
                if not NetflixAccount.validate_email(email):
                    print("Email không hợp lệ, vui lòng chứa '@' và '.'")
                    continue

                password = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
                try:
                    account = NetflixAccount(email)
                    account.password = password
                    current_account = account
                    print("Đăng ký tài khoản Netflix thành công!")
                except ValueError as e:
                    print(f"Lỗi bảo mật mật khẩu: {e}")

            case "2" | "3" | "4" if current_account is None:
                print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")

            case "2":
                current_account.display_info()

            case "3":
                name = input("Nhập tên Profile mới: ").strip()
                if name:
                    current_account.add_profile(name)
                else:
                    print("Tên profile không được để trống!")

            case "4":
                print("Các gói cước hiện có: Basic, Standard, Premium")
                new_plan = input("Nhập gói cước muốn đổi: ").strip()
                current_account.upgrade_plan(new_plan)

            case "5":
                try:
                    new_limit = int(
                        input("Nhập số lượng Profile giới hạn mới: ")
                    )
                    if new_limit <= 0:
                        print("Giới hạn phải là số nguyên lớn hơn 0!")
                        continue
                    NetflixAccount.update_max_profiles(new_limit)
                    print(
                        f"Đã cập nhật giới hạn Profile toàn hệ thống thành "
                        f"{new_limit}"
                    )
                except ValueError:
                    print("Vui lòng nhập một số nguyên hợp lệ!")

            case "6":
                print("\nTạm biệt! Cảm ơn bạn đã sử dụng Netflix.")
                break

            case _:
                print("Chức năng không hợp lệ. Vui lòng chọn lại từ 1 đến 6.")


if __name__ == "__main__":
    main()