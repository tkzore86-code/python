def greet_customer():
    print("welcome to the art supplies!")
    print("the art supplies , just made for you.")

greet_customer()

price_per_art=float(input("enter the price of art in dollars:"))
art_sold=int(input("enter number of art sold:"))

def calculation_total(price, art):
    total=price*art
    return total

total_cost=calculation_total(price_per_art, art_sold)

rounded_total=round(total_cost, 2)
print("total cost:", rounded_total)

amount_paid=float(input("enter the amount paid by the customer:"))

def calculation_change(paid, total):
    change=paid-total
    return change

change_due=calculation_change(amount_paid, rounded_total)
rounded_change=round(change_due, 2)

def thank_you_message(arts):
    if arts>=5:
        return "wow, big order! thanks so much for your support!"
    else:
                return "thanks for stopping by the stand!"

closing_message=thank_you_message(art_sold)

print("")
print("===== lemonade stand receipt =====")
print("price per cup:", price_per_art)
print("cups sold:", art_sold)
print("total cost:", rounded_total)
print("amount paid:", amount_paid)
print("change due:", rounded_change)
print("closing_message")
print("===================================")