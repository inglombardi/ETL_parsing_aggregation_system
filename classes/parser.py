#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from classes.cart_template import Cart
from classes.item_template import Product
from classes.customer_template import Customer
import os
import matplotlib.pyplot as plt
import numpy as np
class CartETL(object):
    """
        A parser to implement a easy ETL solution of the backup system
    """

    def __init__(self, cart: Cart = None):
        # Composition pattern (better aggregation)
        if not isinstance(cart, Cart):
            raise TypeError("CartParser not valid.")
        self.cart = cart



    def save(self, filename):
        """ Save the current state of the cart to a file ---> TRANSFORM + LOAD """
        # Always save inside the 'logs' directory
        logs_dir = os.path.join(os.getcwd(), "logs")
        os.makedirs(logs_dir, exist_ok=True)

        # Use only the base name if the given filename is a full path
        base_name = os.path.basename(filename)

        # Prefix backup name safely
        safe_name = f"backup_{base_name}"
        full_path = os.path.join(logs_dir, safe_name)

        # Save the parsed data to that path
        data = self.parse()
        with open(full_path, "w") as f:
            for customer_email, items in data.items():
                f.write(f"@customer {customer_email}\n")
                for item in items:
                    f.write(f"--item {item['name']} {item['price']}\n")
                f.write("\n")

        print(f"[CartETL] Data Cart backup saved to -> '{full_path}'")

    def parse(self):
        """ Parses the file and populates self.cart ---> EXTRACT """
        parsed_data = {}
        for customer_email, items_dict in self.cart.get_subscribers_items():
            parsed_data[customer_email] = [
                {"name": item.name, "price": item.price}
                for item in items_dict.values()
            ]
        return parsed_data

    def display(self):
        print("\n" + "=" * 100)
        print("PARSING CART DATA")
        print("=" * 100)
        for customer_email, items in self.parse().items():
            print(f"Customer: {customer_email}")
            total = sum([item["price"] for item in items])
            for item in items:
                print(f"   - {item['name']} : {item['price']} €")
            print(f"   TOTAL: {total} €")
            print("-" * 80)
        print("=" * 100 + "\n")

    def get_total_per_customer(self):
        """
        Total per client
        """
        totals = {}
        for customer_email, items in self.parse().items():
            totals[customer_email] = sum([item["price"] for item in items])
        return totals

    def get_overall_total(self):
        """
        Total gain of the website
        """
        return sum(self.get_total_per_customer().values())


    def plot_spending_histogram(self, show: bool = True, save_path: str = None):
        """
        Plot a histogram (bar chart) showing total spending per customer.
        """
        totals = self.get_total_per_customer()
        customers = list(totals.keys())
        values = list(totals.values())
        avg = np.mean(values)
        ul = avg + np.std(values) *2
        ll = avg - np.std(values) *2
        plt.figure(figsize=(8, 5))
        bars = plt.bar(customers, values)
        # Add labels
        plt.title("Customer Spending Distribution")
        plt.xlabel("Customer Email")
        plt.ylabel("Total Spent (€)")
        plt.xticks(rotation=45, ha='right')
        # Add value labels on top of bars
        for bar in bars:
            height = bar.get_height()
            plt.text(
                bar.get_x() + bar.get_width() / 2, height,
                f"{height:.2f} €", ha='center', va='bottom'
            )
        # Add information text
        info_text = (
            f" MEAN - {round(avg,2)} [€] \n"
            f" UL - {round(ul, 2)} [€] \n"
            f" LL - {round(ll, 2)} [€] \n"

        )
        plt.text(0.65, 0.3, info_text, fontsize=12, bbox=dict(facecolor='white', alpha=0.5),
                 transform=plt.gca().transAxes)
        plt.tight_layout()

        if save_path:
            plt.savefig(save_path)
            print(f"[CartETL] Histogram saved to '{save_path}'")

        if show:
            plt.show()
