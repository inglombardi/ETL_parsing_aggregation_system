from classes.customer_template import Customer # to import Bronze or Gold or Silver into the cart
from classes.item_template import Product  # to create items to be added into the cart
class Cart(object):

    def __init__(self, mailing_list):
        self.timestamp = None
        self.subscribers_dict = {customer_mail: dict() for customer_mail in mailing_list}
        """ Example template of subscribers_dict
        subscribers_dict = {  
         'nicola.lombardi@gmail.com' : {‘item1’ : i1,  ....,   ‘itemN’ : iN},
        ‘mauro.tizio@ciao.com’ : {‘item1’ : i1,  ....,   ‘itemN’ : iN},
                                      ...  
        } 
        """
    def get_subscribers(self) -> list:
        return list(self.subscribers_dict.keys())

    def get_subscribers_items(self):
        return self.subscribers_dict.items()
    
    def register_customer(self, customer: Customer , item_list: list):
        if customer.mail in self.get_subscribers():
            raise ValueError("This user is already subscribed to this cart.\n")
        else:
            self.subscribers_dict[customer.mail] = {item.name: item for item in item_list}

    def register_item(self, customer_email: str, item: Product):
        if customer_email not in self.get_subscribers():
            raise ValueError("This user is not subscribed to this cart.\n")
        else:
            # also use update()
            # self.subscriber_dict.update(customer_email: {‘item1’ : item}
            self.subscribers_dict[customer_email][item.name] = item
        

    def unregister_customer(self, customer_email):
        if customer_email not in self.get_subscribers():
            raise ValueError("This user is not subscribed to this cart.\n")
        else:
            del self.subscribers_dict[customer_email]

    def dispatch(self):

        for customer, item_list in self.get_subscribers_items():
            total_bill = 0.0
            for item in item_list.values():
                total_bill += item.price
            print('+'*255)
            print(f"\tCustomer mail : {customer}\n\t Items: {item_list}\n\t Total bill: {total_bill} [€]")
            print('+' * 255)
