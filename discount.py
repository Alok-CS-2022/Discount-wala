money = True

while money: 
    o_amount = float(input("Enter original amount of item: "))
    discount = float(input("Enter the discount % you want to give: "))
    
    final_amount = o_amount - (o_amount * (discount / 100))
    
    print(f"Original amount of item is $ {o_amount} and after discount of {discount}% final amount is $ {final_amount} ")
    
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break  # This breaks the INNER menu loop, so the main loop continues
        elif status == "0":
            print("Program ends")
            money = False
            break  # This also breaks the INNER menu loop
        else:
            print("Invalid number entered")