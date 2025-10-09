from classes.customer_template import Customer
from classes.item_template import Product
from classes.strategy import *

class CustomerBronze(Customer):
    def __init__(self, name: str, surname: str, domain: str):
        super().__init__(name=name, surname=surname, domain=domain)
        self.strategy = bronzePriceStrategy

    def who_I_am(self):
        header_1 = super().who_I_am()
        header_2 = "-" + str(self.strategy)
        words = [header_1, header_2]
        combined = " ".join(words)
        return combined

    #customer1.add_item('t-shirt', 7)  # 1 shirt * 7 units  ---> ___ [€] # total cost expected
    #customer1.add_item('sock', 7)  # 1 sock * 7 units      ---> ___ [€] # total cost expected

    def add_item(self, number: int, item: Product):
        partial = number * item.price()
        if self.happy_hour:
            partial = computer_price_happy_hour(value=partial)
        else:
            partial = computer_price_normal(value=partial)
        self.cost = bronzePriceStrategy(value=partial)


    @property
    def strategy(self):
        return self._strategy

    @strategy.setter
    def strategy(self, new_strat):
        self._strategy = new_strat