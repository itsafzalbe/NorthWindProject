from postgreSQL import ConnectData

db = ConnectData(
    dbname='postgres',
    user='postgres',
    password='123',
    host='localhost',
    port=5433
)

def customer_menu():
    while True:
        print("\nCUSTOMERS MENU")
        print("1. Show Customers Info")
        print("2. Add Customer Info")
        print("3. Edit Customer Info")
        print("4. Delete Customer Info")
        print("5. Back to main menu")
        choice = input("Your choice: ")

        if choice == '1':
            db.show_customer_info()
        elif choice == '2':
            customer_id = input("Enter customer ID: ")
            company_name = input("Enter company name: ")
            contact_name = input("Enter contact name: ")
            contact_title = input("Enter contact title: ")
            address = input("Enter customer address: ")
            city = input("Enter the customer city: ")
            region = input("Enter customer region: ")
            postal_code = input("Enter postal code: ")
            country = input("Enter customer country: ")
            phone = input("Enter customer phone: ")
            fax = input("Enter customer fax: ")
            db.create_customer_info(customer_id, company_name, contact_name, contact_title, address, city, region, postal_code, country, phone, fax)
        elif choice == '3':
            c_id = input("Enter customer ID to edit: ")
            db.edit_customer_info(c_id)
        elif choice == '4':
            c_id = input("Enter the customer ID to delete: ")
            db.delete_customer_info(c_id)
        else:
            break

def employee_menu():
    while True:
        print("\nEMPLOYEES MENU")
        print("1. Show Employees Info")
        print("2. Add Employee Info")
        print("3. Edit Employee Info")
        print("4. Delete Employee Info")
        print("5. Back to main menu")
        choice = input("Your choice: ")

        if choice == '1':
            db.show_emp_info()
        elif choice == '2':
            first_name = input("Enter employee first name: ")
            last_name = input("Enter employee last name: ")
            title = input("Enter employee title: ")
            title_of_courtesy = input("Enter employee title of courtesy: ")
            birth_date = input("Enter employee birth date (YYYY-MM-DD):")
            hire_date = input("Enter employee hire date (YYYY-MM-DD): ")
            address = input("Enter employee address: ")
            city = input("Enter employee city: ")
            region = input("Enter employee region: ")
            postal_code = input("Enter employee postal code: ")
            country = input("Enter employee country: ")
            home_phone = input("Enter employee home phone: ")
            extension = input("Enter employee extension: ")
            notes = input("Enter employee notes: ")
            db.create_emp_info(last_name, first_name, title, title_of_courtesy, birth_date, hire_date, address, city, region, postal_code, country, home_phone, extension, notes)
        elif choice == '3':
            employee_id = int(input("Enter employee ID: "))
            db.edit_emp_info(employee_id)
        elif choice == '4':
            e_id = int(input("Enter employee ID to delete: "))
            db.delete_emp_info(e_id)
        else:
            break

def orders_menu():
    while True:
        print("\nORDERS MENU")
        print("1. Show Orders by ID: ")
        print("2. Add Order")
        print("3. Edit Order")
        print("4. Delete Order")
        print("5. Back to main menu")
        choice = input("Your choice: ")

        if choice == '1':
            ord_id = int(input("Enter the order ID: "))
            db.show_order_info(ord_id)
        elif choice == '2':
            customer_id = input("Enter customer ID: ")
            employee_id = int(input("Enter employee ID: "))
            order_date = input("Enter order date (YYYY-MM-DD): ")
            required_date = input("Enter required date (YYYY-MM-DD): ")
            shipped_date = input("Enter shipped date (YYYY-MM-DD): ")
            ship_via = int(input("Enter the Ship via: "))
            freight = float(input("Enter the freight: "))
            ship_name = input("Enter the ship name: ")
            ship_address = input("Enter the ship address: ")
            ship_city = input("Enter the ship city: ")
            ship_region = input("Enter the ship region: ")
            ship_postal_code = input("Enter the ship postal code: ")
            ship_country = input("Enter the ship country: ")
            db.create_order_info(customer_id, employee_id, order_date, required_date, shipped_date, ship_via, freight, ship_name, ship_address, ship_city, ship_region, ship_postal_code, ship_country)
        elif choice == '3':
            ordr_id = int(input("Enter the order ID to edit: "))
            db.edit_order_info(ordr_id)
        elif choice == '4':
            ordr_id = int(input("Enter order ID to delete: "))
            db.delete_order_info(ordr_id)
        else:
            break


def main_menu():
    while True:
        print("\nMAIN MENU")
        print("1. Customers Menu")
        print("2. Employees Menu")
        print("3. Orders Menu")
        print("4. Quit")
        choice = input("Enter your choice: ")

        if choice == '1':
            customer_menu()
        elif choice == '2':
            employee_menu()
        elif choice == '3':
            orders_menu()
        else:
            db.close()
            print("Exiting program...")
            break

if __name__ == "__main__":
    main_menu()

