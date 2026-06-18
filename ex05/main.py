from abc import ABC, abstractmethod


class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        super().__init__()
        self.name = name
        self.level = level

    def __add__(self, other):
        if type(self) is not type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")

        new_name = f"{self.name} {other.name}"
        new_level = max(self.level, other.level) + 1
        breed_stats = self.get_breed_stats(other)

        return type(self)(
            name=new_name,
            level=new_level,
            **breed_stats
        )

    @abstractmethod
    def unleash_skill(self):
        pass

    @abstractmethod
    def get_breed_stats(self, other):
        pass

    @abstractmethod
    def show_info(self):
        pass


class Pet(Companion):
    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} gầm gừ: "
            f"Tấn công kẻ thù, gây {self.bonus_atk} sát thương!"
        )

    def get_breed_stats(self, other):
        return {
            "bonus_atk": self.bonus_atk + other.bonus_atk
        }

    def show_info(self):
        return f"[Pet] {self.name} | Cấp: {self.level} | Atk: +{self.bonus_atk}"


class Mount(Companion):
    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(
            f">> {self.name} hí vang: "
            f"Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!"
        )

    def get_breed_stats(self, other):
        return {
            "bonus_speed": self.bonus_speed + other.bonus_speed
        }

    def show_info(self):
        return (
            f"[Mount] {self.name} | Cấp: {self.level} | "
            f"Speed: +{self.bonus_speed}"
        )


class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk, bonus_speed, level=1, **kwargs):
        super().__init__(
            name=name,
            level=level,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed,
            **kwargs
        )

    def unleash_skill(self):
        print(f">> {self.name} thị uy:")
        print(f"   - Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")
        print(f"   - Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")

    def get_breed_stats(self, other):
        return {
            "bonus_atk": self.bonus_atk + other.bonus_atk,
            "bonus_speed": self.bonus_speed + other.bonus_speed
        }

    def show_info(self):
        return (
            f"[Dragon] {self.name} | Cấp: {self.level} | "
            f"Atk: +{self.bonus_atk} | Speed: +{self.bonus_speed}"
        )


def show_companions(companions):
    print("\n--- ĐỘI HÌNH SINH VẬT ---")

    if not companions:
        print("Đội hình hiện đang trống.")
        return

    for index, companion in enumerate(companions, start=1):
        print(f"{index}. {companion.show_info()}")


def main():
    print("--- TEST BẪY 1: KHỞI TẠO ABSTRACT CLASS ---")

    try:
        test = Companion("Test")
    except TypeError as error:
        print(f"Lỗi: {error}")

    print("\n--- TẠO PET ---")
    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)

    print(p1.show_info())
    print(p2.show_info())

    print("\n--- LAI TẠO PET ---")
    p3 = p1 + p2
    print(
        f">> Lai tạo thành công! Nhận được: "
        f"{p3.name} "
        f"(Cấp {p3.level}, Atk: {p3.bonus_atk})"
    )

    print("\n--- TEST BẪY 2: PET + MOUNT ---")
    m1 = Mount("Ngựa", bonus_speed=10)

    try:
        wrong_breed = p1 + m1
    except TypeError as error:
        print(f"Lỗi: {error}")

    print("\n--- TEST BẪY 2: PET + SỐ ---")

    try:
        wrong_breed = p1 + 100
    except TypeError as error:
        print(f"Lỗi: {error}")

    print("\n--- TẠO DRAGON ---")
    d1 = Dragon("Rồng Lửa", bonus_atk=500, bonus_speed=200)
    print(d1.show_info())

    print("\n--- ĐA HÌNH: XUẤT CHIẾN ---")
    equipped = [p3, m1, d1]

    for companion in equipped:
        companion.unleash_skill()


if __name__ == "__main__":
    main()