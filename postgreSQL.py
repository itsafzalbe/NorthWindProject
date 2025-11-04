import psycopg2

class ConnectData:
    def __init__(self, dbname, user, password, host='localhost', port=5433):
        self.connection = psycopg2.connect(
            dbname=dbname,
            user=user,
            password=password,
            host=host,
            port=port
        )
        self.cursor = self.connection.cursor()

    # ----------------------------------------------------------------
    # CUSTOMERS
    def create_customer_info(self, customer_id, company_name, contact_name, contact_title, address, city, region, postal_code, country, phone, fax):
        query_create_info = """
        INSERT INTO customers (customer_id, company_name, contact_name, contact_title, address, city, region, postal_code, country, phone, fax)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
        """
        self.cursor.execute(query_create_info, (customer_id, company_name, contact_name, contact_title, address, city, region, postal_code, country, phone, fax))
        self.connection.commit()
        print("Customer Added!!!")

    def show_customer_info(self):
        query = """
        SELECT * FROM customers
        ORDER BY customer_id;
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        print("\nCUSTOMERS")
        for row in rows:
            print(f"""
Customer ID: {row[0]}
Company Name: {row[1]}
Contact Name: {row[2]}
Contact Title: {row[3]}
Address: {row[4]}
City: {row[5]} | Region: {row[6]} | Country: {row[8]}
Postal Code: {row[7]}
Phone: {row[9]}
Fax: {row[10]}""")
            print()

    def edit_customer_info(self, c_id):
        query = """
        SELECT customer_id FROM customers
        WHERE customer_id = %s;
        """
        self.cursor.execute(query, (c_id,))
        result = self.cursor.fetchone()

        if not result:
            print("No customer found with this ID!")
            return

        while True:
            print("\nWHAT TO UPDATE:")
            print("1. Company Name")
            print("2. Contact Name")
            print("3. Contact Title")
            print("4. Address")
            print("5. City")
            print("6. Region")
            print("7. Postal Code")
            print("8. Country")
            print("9. Phone")
            print("10. Fax")
            print("11. Back to Customer Menu")
            choice = input("Your choice: ")
            if choice == "1":
                new_company_name = input("Enter new Company Name: ")
                self.cursor.execute("UPDATE customers SET company_name = %s WHERE customer_id = %s", (new_company_name, c_id))
                self.connection.commit()
                print("Customer Company name Updated!!!")
            elif choice == "2":
                new_contact_name = input("Enter new Contact Name: ")
                self.cursor.execute("UPDATE customers SET contact_name = %s WHERE customer_id = %s", (new_contact_name, c_id))
                self.connection.commit()
                print("Customer Contact name Updated!!!")
            elif choice == "3":
                new_contact_title = input("Enter new Contact Title: ")
                self.cursor.execute("UPDATE customers SET contact_title = %s WHERE customer_id = %s", (new_contact_title, c_id))
                self.connection.commit()
                print("Customer Contact Title Updated!!!")
            elif choice == "4":
                new_address = input("Enter new address: ")
                self.cursor.execute("UPDATE customers SET address = %s WHERE customer_id = %s", (new_address, c_id))
                self.connection.commit()
                print("Customer Address Updated!!!")
            elif choice == "5":
                new_city = input("Enter new City: ")
                self.cursor.execute("UPDATE customers SET city = %s WHERE customer_id = %s", (new_city, c_id))
                self.connection.commit()
                print("Customer City Updated!!!")
            elif choice == "6":
                new_region = input("Enter new Region: ")
                self.cursor.execute("UPDATE customers SET region = %s WHERE customer_id = %s", (new_region, c_id))
                self.connection.commit()
                print("Customer Region Updated!!!")
            elif choice == "7":
                new_postal_code = input("Enter the new postal code: ")
                self.cursor.execute("UPDATE customers SET postal_code = %s WHERE customer_id = %s", (new_postal_code, c_id))
                self.connection.commit()
                print("Customer Postal Code Updated!!!")
            elif choice == "8":
                new_country = input("Enter the new Country: ")
                self.cursor.execute("UPDATE customers SET country = %s WHERE customer_id = %s", (new_country, c_id))
                self.connection.commit()
                print("Customer Country Updated!!!")
            elif choice == "9":
                new_phone = input("Enter the new phone: ")
                self.cursor.execute("UPDATE customers SET phone = %s WHERE customer_id = %s", (new_phone, c_id))
                self.connection.commit()
                print("Customer Phone Updated!!!")
            elif choice == "10":
                new_fax = input("Enter the new fax: ")
                self.cursor.execute("UPDATE customers SET fax = %s WHERE customer_id = %s", (new_fax, c_id))
                self.connection.commit()
                print("Customer Fax Updated!!!")
            else:
                break

    def delete_customer_info(self, customer_id):
        query_delete_order_info = """
        DELETE FROM orders
        WHERE customer_id = %s;
        """
        self.cursor.execute(query_delete_order_info, (customer_id,))

        query_delete_customer_info = """
        DELETE FROM customers
        WHERE customer_id = %s;
        """
        self.cursor.execute(query_delete_customer_info, (customer_id,))
        self.connection.commit()
        print(f"Customer with ID {customer_id} deleted!")

    # ----------------------------------------------------------------
    #EMPLOYEES
    def create_emp_info(self, last_name, first_name, title, title_of_courtesy, birth_date, hire_date, address, city, region, postal_code, country, home_phone, extension, notes):
        query_create_emp = """
        INSERT INTO employees (last_name, first_name, title, title_of_courtesy, birth_date, hire_date, address, city, region, postal_code, country, home_phone, extension, notes)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
        """
        self.cursor.execute(query_create_emp, (last_name, first_name, title, title_of_courtesy, birth_date, hire_date, address, city, region, postal_code, country, home_phone, extension, notes))
        self.connection.commit()
        print("Employee Added!!!")

    def show_emp_info(self):
        query = """
        SELECT * FROM employees
        ORDER BY employee_id;
        """
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        print("\nEMPLOYEES")
        for row in rows:
            notes = row[14] if row[14] else "(No notes available)"
            print(f"""
Employee ID: {row[0]}
Employee first name: {row[2]}
Employee last name: {row[1]}
Title: {row[3]}
Title of Courtesy: {row[4]}
Birth Date: {row[5]}
Hire Date: {row[6]}
Address: {row[7]}
City: {row[8]} | Region: {row[9]} | Country: {row[11]}
Postal Code: {row[10]}
Home phone: {row[12]}
Extension: {row[13]}
Notes: {notes}
""")
            print()

    def edit_emp_info(self, e_id):
        query = """
        SELECT employee_id FROM employees
        WHERE employee_id = %s;
        """
        self.cursor.execute(query, (e_id,))
        result = self.cursor.fetchone()

        if not result:
            print("No employee found with this ID!")
            return

        while True:
            print("\nWHAT TO UPDATE:")
            print("1. Employee Name")
            print("2. Employee Title")
            print("3. Employee Title of Courtesy")
            print("4. Employee Birth Date")
            print("5. Employee Hire Date")
            print("6. Employee Address")
            print("7. Employee City")
            print("8. Employee Region")
            print("9. Employee Postal Code")
            print("10. Employee Country")
            print("11. Employee Home Phone")
            print("12. Employee Extension")
            print("13. Employee Notes")
            print("14. Back to employee menu")
            choice = input("Your choice: ")
            if choice == '1':
                f_name = input("Enter Updated Employee First Name: ")
                l_name = input("Enter Updated Employee Last Name: ")
                self.cursor.execute("UPDATE employees SET last_name = %s, first_name = %s WHERE employee_id = %s;", (f_name, l_name, e_id))
                self.connection.commit()
                print("Name Updated!!!")
            elif choice == '2':
                new_title = input("Enter Updated Employee Title: ")
                self.cursor.execute("UPDATE employees SET title = %s WHERE employee_id = %s;", (new_title, e_id))
                self.connection.commit()
                print("Employee Title Updated!!!")
            elif choice == '3':
                new_title_of_courtesy = input("Enter Updated Employee Title of Courtesy: ")
                self.cursor.execute("UPDATE employees SET title_of_courtesy = %s WHERE employee_id = %s;", (new_title_of_courtesy, e_id))
                self.connection.commit()
                print("Employee Title of Courtesy Updated!!!")
            elif choice == '4':
                new_birth_date = input("Enter Updated Employee Birth Date (YYYY-MM-DD): ")
                self.cursor.execute("UPDATE employees SET birth_date = %s WHERE employee_id = %s;", (new_birth_date, e_id))
                self.connection.commit()
                print("Employee Birth Date Updated!!!")
            elif choice == '5':
                new_hire_date = input("Enter Updated Employee Hire Date (YYYY-MM-DD): ")
                self.cursor.execute("UPDATE employees SET hire_date = %s WHERE employee_id = %s;", (new_hire_date, e_id))
                self.connection.commit()
                print("Employee Hire Date Updated!!!")
            elif choice == '6':
                new_address = input("Enter Updated Employee Address: ")
                self.cursor.execute("UPDATE employees SET address = %s WHERE employee_id = %s;", (new_address, e_id))
                self.connection.commit()
                print("Employee Address Updated!!!")
            elif choice == '7':
                new_city = input("Enter Updated Employee City: ")
                self.cursor.execute("UPDATE employees SET city = %s WHERE employee_id = %s;", (new_city, e_id))
                self.connection.commit()
                print("Employee City Updated!!!")
            elif choice == '8':
                new_region = input("Enter Updated Employee Region: ")
                self.cursor.execute("UPDATE employees SET region = %s WHERE employee_id = %s;", (new_region, e_id))
                self.connection.commit()
                print("Employee Region Updated!!!")
            elif choice == '9':
                new_postal_code = input("Enter Updated Employee Postal Code: ")
                self.cursor.execute("UPDATE employees SET postal_code = %s WHERE employee_id = %s;", (new_postal_code, e_id))
                self.connection.commit()
                print("Employee Postal Code Updated!!!")
            elif choice == '10':
                new_country = input("Enter Updated Employee Country: ")
                self.cursor.execute("UPDATE employees SET country = %s WHERE employee_id = %s;", (new_country, e_id))
                self.connection.commit()
                print("Employee Country Updated!!!")
            elif choice == '11':
                new_home_phone = input("Enter Updated Employee Home Phone: ")
                self.cursor.execute("UPDATE employees SET home_phone = %s WHERE employee_id = %s;", (new_home_phone, e_id))
                self.connection.commit()
                print("Employee Home Phone Updated!!!")
            elif choice == '12':
                new_extension = input("Enter Updated Employee Extension: ")
                self.cursor.execute("UPDATE employees SET extension = %s WHERE employee_id = %s;", (new_extension, e_id))
                self.connection.commit()
                print("Employee Extension Updated!!!")
            elif choice == '13':
                new_notes = input("Enter Updated Employee Note: ")
                self.cursor.execute("UPDATE employees SET notes = %s WHERE employee_id = %s;", (new_notes, e_id))
                self.connection.commit()
                print("Employee Notes Updated!!!")
            else:
                break


    def delete_emp_info(self, emp_id):
        query_delete_order_info = """
        DELETE FROM orders
        WHERE employee_id = %s;
        """
        self.cursor.execute(query_delete_order_info, (emp_id,))

        query_delete_employee_info = """
        DELETE FROM employees
        WHERE employee_id = %s;
        """
        self.cursor.execute(query_delete_employee_info, (emp_id,))
        self.connection.commit()
        print(f"Employee with ID {emp_id} deleted!!!")

    # ----------------------------------------------------------------
    #ORDERS
    def create_order_info(self, customer_id, employee_id, order_date, required_date, shipped_date, ship_via, freight, ship_name, ship_address, ship_city, ship_region, ship_postal_code, ship_country):
        query_c = "SELECT customer_id FROM customers WHERE customer_id = %s;"
        self.cursor.execute(query_c, (customer_id,))
        customer = self.cursor.fetchone()

        query_e = "SELECT employee_id FROM employees WHERE employee_id = %s;"
        self.cursor.execute(query_e, (employee_id,))
        employee = self.cursor.fetchone()

        if not customer or not employee:
            print("Customer or Employee not found! Add them first.")
            return
        query = """
        INSERT INTO orders (customer_id, employee_id, order_date, required_date, shipped_date, ship_via, freight, ship_name, ship_address, ship_city, ship_region, ship_postal_code, ship_country)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
        """
        self.cursor.execute(query, (customer_id, employee_id, order_date, required_date, shipped_date, ship_via, freight, ship_name, ship_address, ship_city, ship_region, ship_postal_code, ship_country))
        self.connection.commit()
        print("Order Created!")

    def show_order_info(self, order_id):
        query = """ SELECT * FROM orders WHERE order_id = %s; """
        self.cursor.execute(query, (order_id,))
        row = self.cursor.fetchone()

        if not row:
            print(f"No order found with ID {order_id}")
            return

        print(f"\nORDER WITH THE ID: {order_id}")
        print(f"""
Customer ID: {row[1]}
Employee ID: {row[2]}
Order Date: {row[3]}
Required Date: {row[4]}
Shipped Date: {row[5]}
Ship Via: {row[6]}
Freight: {row[7]}
Ship Name: {row[8]} | Ship Address: {row[9]} | Ship City: {row[10]}
Ship Region: {row[11]} | Ship PostalCode: {row[12]} | Ship Country: {row[13]}
""")
        print()
    def edit_order_info(self, order_id):
        query = """
        SELECT order_id FROM orders
        WHERE order_id = %s;
        """
        self.cursor.execute(query, (order_id,))
        result = self.cursor.fetchone()

        if not result:
            print("No Order found with this ID!")
            return

        while True:
            print("\nWHAT TO UPDATE")
            print("1. Customer ID")
            print("2. Employee ID")
            print("3. Order Date")
            print("4. Required Date")
            print("5. Shipped Date")
            print("6. Ship Via")
            print("7. Freight")
            print("8. Ship Name")
            print("9. Ship address")
            print("10. Ship City")
            print("11. Ship Region")
            print("12. Ship Postal Code")
            print("13. Ship Country")
            print("14. Back to Orders Menu")
            choice = input("Your choice: ")
            if choice == '1':
                new_customer_id = input("Enter new customer ID: ")
                query_c = "SELECT customer_id FROM customers WHERE customer_id = %s;"
                self.cursor.execute(query_c, (new_customer_id,))
                customer = self.cursor.fetchone()

                if not customer:
                    print("Customer not found! Add them first.")
                    return
                self.cursor.execute("UPDATE orders SET customer_id = %s WHERE order_id = %s;", (new_customer_id, order_id))
                self.connection.commit()
                print("Order Customer ID Updated!!!")
            elif choice == '2':
                new_employee_id = input("Enter new employee ID: ")
                query_e = "SELECT employee_id FROM employees WHERE employee_id = %s;"
                self.cursor.execute(query_e, (new_employee_id,))
                employee = self.cursor.fetchone()

                if not employee:
                    print("Employee not found! Add them first.")
                    return
                self.cursor.execute("UPDATE orders SET employee_id = %s WHERE order_id = %s;", (new_employee_id, order_id))
                self.connection.commit()
                print("Order Employee ID Updated!!!")
            elif choice == '3':
                new_order_date = input("Enter the new order date:(YYYY-MM-DD) ")
                self.cursor.execute("UPDATE orders SET order_date = %s WHERE order_id = %s", (new_order_date, order_id))
                self.connection.commit()
                print("Order Date Updated!!!")
            elif choice == '4':
                new_required_date = input("Enter the new required date:(YYYY-MM-DD) ")
                self.cursor.execute("UPDATE orders SET required_date = %s WHERE order_id = %s", (new_required_date, order_id))
                self.connection.commit()
                print("Required Date Updated!!!")
            elif choice == '5':
                new_shipped_date = input("Enter the new shipped date: ")
                self.cursor.execute("UPDATE orders SET shipped_date = %s WHERE order_id = %s", (new_shipped_date, order_id))
                self.connection.commit()
                print("Shipped Date Updated!!!")
            elif choice == '6':
                new_ship_via = int(input("Enter the new ship via: "))
                self.cursor.execute("UPDATE orders SET ship_via = %s WHERE order_id = %s", (new_ship_via, order_id))
                self.connection.commit()
                print("Ship Via Updated!!!")
            elif choice == '7':
                new_freight = float(input("Enter the new freight: "))
                self.cursor.execute("UPDATE orders SET freight = %s WHERE order_id = %s", (new_freight, order_id))
                self.connection.commit()
                print("Freight Updated!!!")
            elif choice == '8':
                new_ship_name = input("Enter the new ship name: ")
                self.cursor.execute("UPDATE orders SET ship_name = %s WHERE order_id = %s", (new_ship_name, order_id))
                self.connection.commit()
                print("Ship Name Updated!!!")
            elif choice == '9':
                new_ship_address = input("Enter the new ship address: ")
                self.cursor.execute("UPDATE orders SET ship_address = %s WHERE order_id = %s", (new_ship_address, order_id))
                self.connection.commit()
                print("Ship Address Updated!!!")
            elif choice == '10':
                new_ship_city = input("Enter the new ship City: ")
                self.cursor.execute("UPDATE orders SET ship_city = %s WHERE order_id = %s", (new_ship_city, order_id))
                self.connection.commit()
                print("Ship City Updated!!!")
            elif choice == '11':
                new_ship_region = input("Enter the new ship Region: ")
                self.cursor.execute("UPDATE orders SET ship_region = %s WHERE order_id = %s", (new_ship_region, order_id))
                self.connection.commit()
                print("Ship Region Updated!!!")
            elif choice == '12':
                new_ship_postalcode = input("Enter the new ship Postal Code: ")
                self.cursor.execute("UPDATE orders SET ship_postal_code = %s WHERE order_id = %s", (new_ship_postalcode, order_id))
                self.connection.commit()
                print("Ship Postal Code Updated!!!")
            elif choice == '13':
                new_ship_country = input("Enter the new ship country: ")
                self.cursor.execute("UPDATE orders SET ship_country = %s WHERE order_id = %s", (new_ship_country, order_id))
                self.connection.commit()
                print("Ship Country Updated!!!")
            else:
                break

    def delete_order_info(self, order_id):
        query_delete_order = """DELETE FROM orders WHERE order_id = %s;"""
        self.cursor.execute(query_delete_order, (order_id,))
        self.connection.commit()
        print(f"Order with the ID {order_id} deleted!!!")

    # ----------------------------------------------------------------
    def close(self):
        self.cursor.close()
        self.connection.close()
        print("Database connection closed.")


