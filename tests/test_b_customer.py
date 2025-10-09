"""
Show how create a Bronze customer and register it into the cart.
The customer should add some items to his cart and print the bill (at least three items).
"""

from classes.c_bronze import CustomerBronze
from classes.item_template import Product
from classes.cart_template import Cart
from classes.support_functions import *
from classes.git_support_functions import *
from classes.parser import CartETL

def complete_bronze_test():
    #####################
    # LOG FILE
    #####################
    sublog_test = "test_b_customer_py"
    # Initialize log file using support function
    log_file = create_and_write_log(header=sublog_test)
    print("Log file created at:", log_file)

    with open(log_file, 'a') as f:
        #####################
        # GIT HASH
        #####################

        # Print git hash to log
        git_hashes_list = get_code_git_rev(file_log=log_file, log_en=True)
        f.write(f"Git hash: {git_hashes_list}")

        print("Start of the test")
        print('-' * 80)
        create_and_write_log()
        print('-' * 80)

        # Create a Bronze customer
        customer1 = CustomerBronze(name="Nicola", surname="Lombardi", domain="gmail.com")
        print(customer1.who_I_am())  # Nicola Lombardi -

        #using Getters()
        print(customer1.mail)  #
        print(customer1.strategy)  # bronzePriceStrategy
        print(customer1.happy_hour)  # False
        print(customer1.cost)  # 0.0
        print('-' * 80)


        customer2 = CustomerBronze(name="Mauro", surname="Tizio", domain="ciao.com")
        print(customer2.who_I_am())  # Mauro Tizio -
        print(customer2.mail)  #
        print(customer2.strategy)  # bronzePriceStrategy
        print(customer2.happy_hour)  # False
        print(customer2.cost)  # 0.0
        print('-' * 80)


        # Create some items
        item1 = Product(name="t-shirt", price=7)
        item2 = Product(name="sock", price=3)
        item3 = Product(name="shoes", price=50)
        print(item1)  # Product ITEM:t-shirt7  €
        print(item2)  # Product ITEM:sock3  €
        print(item3)  # Product ITEM:shoes50  €
        print('-' * 80)


        # Create a cart and register the customer with some items
        cart = Cart(mailing_list=[])
        cart.register_customer(customer=customer1, item_list=[item1, item2])
        cart.register_customer(customer=customer2, item_list=[item3])
        print(cart.get_subscribers())  # ['
        print(cart.get_subscribers_items())  # dict_items([('
        print('-' * 80)
        # Add another item to customer1
        cart.register_item(customer_email=customer1.mail, item=item3)
        print(cart.get_subscribers_items())  # dict_items([('
        print('-' * 80)
        # Print the bill for each customer
        cart.dispatch()
        print('-' * 80)
        # Try to register again customer1 (should raise an exception)
        try:
            cart.register_customer(customer=customer1, item_list=[item1, item2])
        except ValueError as ve:
            print(ve)  # This user is already subscribed to this cart.
        print('-' * 80)
        # Try to add an item to a non-registered customer (should raise an exception)
        try:
            cart.register_item(customer_email="simo.hey@g.com", item=item3)
        except ValueError as ve:
            print(ve)  # This user is not subscribed to this cart.
        print('-' * 80)
        # Try to unregister a non-registered customer (should raise an exception)
        try:
            cart.unregister_customer(customer_email="weiciao@g.com")
        except ValueError as ve:
            print(ve)  # This user is not subscribed to this cart.
        print('-' * 80)
        # Unregister customer2
        cart.unregister_customer(customer_email=customer2.mail)
        print(cart.get_subscribers())  # ['
        print(cart.get_subscribers_items())  # dict_items([('
        print('-' * 80)
        # Print the bill for each customer
        cart.dispatch()
        print('-' * 80)
        # Try to unregister again customer2 (should raise an exception)
        try:
            cart.unregister_customer(customer_email=customer2.mail)
        except ValueError as ve:
            print(ve)  # This user is not subscribed to this cart.
        print('-' * 80)
        # Print the bill for each customer
        cart.dispatch()
        print('-' * 80)
        # End of the test

        print("End of the test")

        # Post Processing
        etl_obj_parser = CartETL(cart=cart)
        etl_obj_parser.display()
        etl_obj_parser.save(filename=f'backup_test_of_{log_file}')


        # Statistics

        totals = etl_obj_parser.get_total_per_customer()
        print(totals)
        print("Global total of the website :", etl_obj_parser.get_overall_total(), "€")
        etl_obj_parser.plot_spending_histogram(show=True) # , save_path=os.path.join(f"statistics\\test_{log_file}.png"))
