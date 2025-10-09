class Product(object):
    allowed_extra_chars = {'-', '_'}  # global variable into a class

    def __init__(self, name: str, price: float):
        self.name = name.lower().strip()
        if len(self.name) > 15 or not self.is_valid_name(self.name):
            raise ValueError(
                f"Invalid product name '{self.name}'. "
                "Allowed characters: letters, '-', '_' and max length 15."
            )
        self.price = price

    @staticmethod
    def is_valid_name(name: str) -> bool:
        """Check if the name contains only letters or allowed extra chars."""
        allowed_extra_chars = Product.allowed_extra_chars
        return all(ch.isalpha() or ch in allowed_extra_chars for ch in name)


    def __str__(self):  # override in a Object Class method that will be in each child class with this definition
            return str(self.__class__.__name__) + " ITEM:" + str(self.name) + str(self.price) + " \n"

    # ---- Name
    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, new_name):
        self._name = new_name


    # --- Price
    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, new_price):
        self._price = new_price