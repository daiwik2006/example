import mysql.connector

# Connect to the MySQL database
connection = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Jayanth7387@',
    database='LittleLemonDB'
)

cursor = connection.cursor()

def view_bookings():
    cursor.execute("SELECT * FROM Bookings")
    for row in cursor.fetchall():
        print(row)

def view_customers():
    cursor.execute("SELECT * FROM Customers")
    for row in cursor.fetchall():
        print(row)

def add_booking():
    cust_id = int(input("Enter Customer ID: "))
    booking_date = input("Enter Booking Date (YYYY-MM-DD): ")
    table_number = int(input("Enter Table Number: "))
    guests = int(input("Enter Number of Guests: "))
    
    cursor.callproc('AddBooking', [cust_id, booking_date, table_number, guests])
    connection.commit()
    print("✅ Booking added successfully!")

def update_booking():
    booking_id = int(input("Enter Booking ID to update: "))
    new_date = input("Enter New Date (YYYY-MM-DD): ")
    new_table = int(input("Enter New Table Number: "))
    new_guests = int(input("Enter New Guest Count: "))

    cursor.callproc('UpdateBooking', [booking_id, new_date, new_table, new_guests])
    connection.commit()
    print("✅ Booking updated successfully!")

def cancel_booking():
    booking_id = int(input("Enter Booking ID to cancel: "))
    cursor.callproc('CancelBooking', [booking_id])
    connection.commit()
    print("❌ Booking cancelled successfully!")

def get_max_booking():
    cursor.callproc('GetMaxQuantity')
    for result in cursor.stored_results():
        for row in result.fetchall():
            print(row)

def manage_booking():
    cust_id = int(input("Enter Customer ID: "))
    cursor.callproc('ManageBooking', [cust_id])
    for result in cursor.stored_results():
        print("Total bookings for this customer:", result.fetchall()[0][0])

# Menu-driven interface
while True:
    print("\n===== 🍋 Little Lemon Booking System =====")
    print("1️⃣ View All Bookings")
    print("2️⃣ View All Customers")
    print("3️⃣ Add Booking")
    print("4️⃣ Update Booking")
    print("5️⃣ Cancel Booking")
    print("6️⃣ Show Max Guests Booking")
    print("7️⃣ Manage Booking (Count)")
    print("0️⃣ Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        view_bookings()
    elif choice == '2':
        view_customers()
    elif choice == '3':
        add_booking()
    elif choice == '4':
        update_booking()
    elif choice == '5':
        cancel_booking()
    elif choice == '6':
        get_max_booking()
    elif choice == '7':
        manage_booking()
    elif choice == '0':
        break
    else:
        print("❗ Invalid choice, try again.")

cursor.close()
connection.close()
print("✅ Connection closed successfully.")