from tests.test_b_customer import complete_bronze_test


if __name__ == '__main__':
    """
    Example from SW requirements:
    
    # NORMAL BILLING  
    customer1 = Customer()
    customer1.add_drink(1, 7)
    customer1.get_actual_dress()
    # START HAPPY HOUR (50% discount)  
    customer1.__class__ = CustomerHappyHour  # new behaviour 
    # You are changing class at runtime! # It is possible, but are we sure it is a good idea? 
    customer1.add_drink(2, 5)
    customer1.get_actual_dress()
    # FINAL BILL  
    customer1.get_actual_dress()
    customer1.print_bill()  # 12
    
    """
    complete_bronze_test() # final test on Bronze category
