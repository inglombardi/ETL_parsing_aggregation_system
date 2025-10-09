from classes.support_functions import  *
from classes.time_template import MyTime
from datetime import datetime


class Customer(object):
    def __init__(self, name: str, surname: str, domain: str):
        from classes.time_template import MyTime
        self.name = name.lower()
        if len(self._name) > 255 or not self._name.isalpha():
            raise ValueError("Name cannot exceed 255 characters and must contain only letters")
        self.surname = surname.lower()
        if len(self._surname) > 255 or not self._surname.isalpha():
            raise ValueError("Surname cannot exceed 255 characters and must contain only letters")


        # building email
        self._mail = self.build_email(domain=domain.lower())

        # progressive bill -> default to 0.00€
        self._cost = 0.0

        # happy hour
        self._happy_hour = False  # for example

        # timestamp of creation
        self._timestamp = MyTime.from_datetime(datetime.now())

        if self._timestamp is None:
            raise ValueError("Timestamp cannot be None")
        t18 = MyTime(sec_time=0, min_time=0, hour_time=18)
        t23 = MyTime(sec_time=59, min_time=59, hour_time=23)
        if self._timestamp.greater_than(t18) and not self._timestamp.greater_than(t23):
            self._happy_hour = True


    def __str__(self):  # override in a Object Class method that will be in each child class with this definition
        return str(self.__class__.__name__) + " total_orders_cost_Summary:" + str(self._cost) + " \n"

    #########################
    # /* setter and getter */
    #########################

    # ---- Name
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, new_name):
        self._name = new_name

    # ---- Surname
    @property
    def surname(self):
        return self._surname
    @surname.setter
    def surname(self, new_surname):
        self._surname = new_surname

    # ---- Email
    def build_email(self, domain: str):
        if not Customer.valid_domain(domain=domain):
            self._mail = '(missing email)'
            lenlst = len(list(domain.split(".")))
            raise ValueError(f"The domain '{domain}' cannot have Length of {lenlst}"
                             )
        return f"{self.name.lower().strip()}.{self.surname.lower().strip()}@{domain}"

    @property
    def mail(self):
        return self._mail

    @mail.setter
    def mail(self, mail: str):
         self._mail = mail

    # ---- Cost
    @property
    def cost(self):
        return self._cost

    @cost.setter
    def cost(self, value):
        self._cost += value

    # ---- Happy hour
    @property
    def happy_hour(self):
        return self._happy_hour

    def happy_hour_toggle(self):
        self._happy_hour = not self._happy_hour



    def print_bill(self):
        print(self.cost)



    # =================================
    #       Static support functions
    # =================================

    @staticmethod
    def valid_domain(domain) -> bool:
        domain = domain.split(".") # example it.hi.com
        length = len(domain)
        if length <= 1:
            return False
        return True



    # =================================
    #       Unittest support functions
    # =================================
    def valid_email(self):
        """ This method has been called by test_valid_email
        This method should call valid_name_surname and valid_domain subroutines
        :return: True or False
        """
        if self.valid_name_surname() == self.valid_domain(): # if True == True
            return True
        else:
            return False

    def valid_name_surname(self):
        """ This method has been called by test_email_name_surname_match
        for example:
            "nicola.lombardi@hi.com".split("@")
            ['nicola.lombardi', 'hi.com']
        :return: T or F
        """
        local_part = self._mail.split('@')[0]
        expected_part = f"{self._name.lower()}.{self._surname.lower()}"
        if local_part != expected_part:
            raise ValueError("The name and surname do not match the email's local part")
        return True

    def who_I_am(self):
        return describe_obj(d=self.__dict__)