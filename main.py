class Atm:

    def __init__(self):
        self.pin = ''
        self.balance = 0
        self.main()

    def main(self):
        user_input = input("""
        Hi! choose a option,
        1. select 1 for set pin 
        2. select 2 for change pin 
        3. select 3 for deposite cash
        4. select 4 for check balance
        5. select 5 for withdraw cash
        6. exit()
        """)    

        if user_input == '1':
            # set pin 
            self.set_pin()
            
        elif user_input == '2':
            # change pin
            pass
        elif user_input == '3':
            # deposite cash
            pass
        elif user_input == '4':
            # check balance
            pass
        elif user_input == '5':
            # withdraw cash
            pass
        else:
            exit()

    def set_pin(self):
        user_pin = input("Enter your pin ")
        self.pin = user_pin
        print("Pin set successfully ")    

obj = Atm()
