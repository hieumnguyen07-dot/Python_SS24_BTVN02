class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = points 

    @property
    def points(self):
        return self.__points
    
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print(f"Lỗi: Dữ liệu điểm '{value}' không hợp lệ!")

    def add_points(self, amount):
        new_total = self.__points + amount
        self.points = new_total

    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000

card1 = MemberCard("Le Van C", 100)
print("Thử gán điểm -50:")

card1.points = -50 
print(f"Điểm hiện tại vẫn là: {card1.points}")

check = MemberCard.is_eligible_for_voucher(250000)
print(f"Hóa đơn 250k có được tặng Voucher không? {'Có' if check else 'Không'}")

card1.add_points(50)
print(f"Khách hàng: {card1.customer_name} | Điểm sau khi cộng: {card1.points}")