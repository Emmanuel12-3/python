def calculate_discount(price=(float(input("Enter original price"))),discount_percent =(float(input("discount percentage")))):
     discount = price*(discount_percent/100) 
     final_price = price - discount
     if discount_percent >= 20:
        return final_price
     else:
        return price
print(calculate_discount())


