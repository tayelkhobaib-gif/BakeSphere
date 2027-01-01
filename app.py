import streamlit as st

st.set_page_config(page_title="BakeSphere - Bakery Management", page_icon="🧁", layout="centered")

# Light pink bakery theme styling
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF0F5;
        color: #4A1C2F;
    }
    .stButton>button {
        background-color: #D81B60;
        color: #FFFFFF;
        border-radius: 8px;
        border: none;
        padding: 0.45rem 1.2rem;
    }
    .stButton>button:hover {
        background-color: #B0154E;
        color: #FFFFFF;
    }
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        padding: 12px;
        border-radius: 10px;
        border: 1px solid #F4C2D7;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Initialize basic session variables (no lists or dictionaries)
if "initialized" not in st.session_state:
    st.session_state.initialized = True
    st.session_state.signed_up = False
    st.session_state.logged_in = False
    st.session_state.saved_user = ""
    st.session_state.saved_pass = ""
    st.session_state.attempts = 0

    # Product names
    st.session_state.name1 = "Chocolate Cake"
    st.session_state.name2 = "Cupcake"
    st.session_state.name3 = "Cookies"
    st.session_state.name4 = "Brownies"
    st.session_state.name5 = "Donuts"

    # Prices (PKR)
    st.session_state.price1 = 1500
    st.session_state.price2 = 250
    st.session_state.price3 = 400
    st.session_state.price4 = 350
    st.session_state.price5 = 300

    # Stock quantities (max 100)
    st.session_state.stock1 = 20
    st.session_state.stock2 = 40
    st.session_state.stock3 = 50
    st.session_state.stock4 = 30
    st.session_state.stock5 = 35

    # Total units sold
    st.session_state.sold1 = 0
    st.session_state.sold2 = 0
    st.session_state.sold3 = 0
    st.session_state.sold4 = 0
    st.session_state.sold5 = 0

    # Current order quantities & duplicate flags
    st.session_state.order1 = 0
    st.session_state.order2 = 0
    st.session_state.order3 = 0
    st.session_state.order4 = 0
    st.session_state.order5 = 0
    st.session_state.picked1 = False
    st.session_state.picked2 = False
    st.session_state.picked3 = False
    st.session_state.picked4 = False
    st.session_state.picked5 = False

    # Sales tracking, receipt & history
    st.session_state.total_orders = 0
    st.session_state.total_revenue = 0.0
    st.session_state.total_discounts = 0.0
    st.session_state.last_receipt = ""
    st.session_state.order_history = ""

st.title("🧁 BakeSphere")
st.caption("Simple Bakery Management System")

# ---------------- SIGN UP ----------------
if not st.session_state.signed_up:
    st.subheader("Create Account (Sign Up)")
    new_user = st.text_input("Enter a Username")
    new_pass = st.text_input("Enter a Password", type="password")

    if st.button("Sign Up"):
        if new_user.strip() == "" or new_pass.strip() == "":
            st.warning("Please enter both a username and a password.")
        else:
            st.session_state.saved_user = new_user.strip()
            st.session_state.saved_pass = new_pass.strip()
            st.session_state.signed_up = True
            st.success("Account created! Please log in.")
            st.rerun()

# ---------------- LOGIN (3 ATTEMPTS) ----------------
elif not st.session_state.logged_in:
    st.subheader("Login")
    if st.session_state.attempts >= 3:
        st.error("Account locked after 3 failed login attempts.")
    else:
        st.info("Attempts remaining: " + str(3 - st.session_state.attempts))
        login_user = st.text_input("Username")
        login_pass = st.text_input("Password", type="password")

        if st.button("Login"):
            if login_user.strip() == st.session_state.saved_user and login_pass.strip() == st.session_state.saved_pass:
                st.session_state.logged_in = True
                st.success("Login successful!")
                st.rerun()
            else:
                st.session_state.attempts += 1
                if st.session_state.attempts >= 3:
                    st.error("Maximum 3 attempts reached. Access denied.")
                else:
                    st.error("Invalid credentials. Try again.")

# ---------------- MAIN MENU ----------------
else:
    st.sidebar.title("BakeSphere Menu")
    st.sidebar.caption("Logged in as: " + st.session_state.saved_user)
    choice = st.sidebar.selectbox(
        "Choose an Action",
        (
            "View Stock",
            "Search Item",
            "Place Order & Billing",
            "Order History",
            "Restock Items",
            "Update Prices",
            "Sales Report",
            "Logout"
        )
    )

    if choice == "Logout":
        st.session_state.logged_in = False
        st.session_state.attempts = 0
        st.rerun()

    # 1. VIEW STOCK
    elif choice == "View Stock":
        st.subheader("Current Bakery Stock")
        col1, col2 = st.columns(2)
        with col1:
            st.metric(st.session_state.name1, str(st.session_state.stock1) + " pcs", "PKR " + str(st.session_state.price1))
            st.metric(st.session_state.name2, str(st.session_state.stock2) + " pcs", "PKR " + str(st.session_state.price2))
            st.metric(st.session_state.name3, str(st.session_state.stock3) + " pcs", "PKR " + str(st.session_state.price3))
        with col2:
            st.metric(st.session_state.name4, str(st.session_state.stock4) + " pcs", "PKR " + str(st.session_state.price4))
            st.metric(st.session_state.name5, str(st.session_state.stock5) + " pcs", "PKR " + str(st.session_state.price5))

        st.markdown("---")
        st.write("**Low Stock Alerts (10 or fewer):**")
        note = ""
        if st.session_state.stock1 <= 10:
            note += "- " + st.session_state.name1 + " is low (" + str(st.session_state.stock1) + " left)\n"
        if st.session_state.stock2 <= 10:
            note += "- " + st.session_state.name2 + " is low (" + str(st.session_state.stock2) + " left)\n"
        if st.session_state.stock3 <= 10:
            note += "- " + st.session_state.name3 + " is low (" + str(st.session_state.stock3) + " left)\n"
        if st.session_state.stock4 <= 10:
            note += "- " + st.session_state.name4 + " is low (" + str(st.session_state.stock4) + " left)\n"
        if st.session_state.stock5 <= 10:
            note += "- " + st.session_state.name5 + " is low (" + str(st.session_state.stock5) + " left)\n"

        if note == "":
            st.success("All items are well stocked.")
        else:
            st.warning(note)

    # 2. SEARCH ITEM
    elif choice == "Search Item":
        st.subheader("Search Bakery Item")
        query = st.text_input("Type item name (e.g., Cake, Cupcake, Donuts)").strip().lower()

        if query != "":
            found = False
            if query in st.session_state.name1.lower():
                found = True
                st.info(st.session_state.name1 + " — PKR " + str(st.session_state.price1) + " | Stock: " + str(st.session_state.stock1))
            if query in st.session_state.name2.lower():
                found = True
                st.info(st.session_state.name2 + " — PKR " + str(st.session_state.price2) + " | Stock: " + str(st.session_state.stock2))
            if query in st.session_state.name3.lower():
                found = True
                st.info(st.session_state.name3 + " — PKR " + str(st.session_state.price3) + " | Stock: " + str(st.session_state.stock3))
            if query in st.session_state.name4.lower():
                found = True
                st.info(st.session_state.name4 + " — PKR " + str(st.session_state.price4) + " | Stock: " + str(st.session_state.stock4))
            if query in st.session_state.name5.lower():
                found = True
                st.info(st.session_state.name5 + " — PKR " + str(st.session_state.price5) + " | Stock: " + str(st.session_state.stock5))

            if not found:
                st.warning("No matching bakery item found.")

    # 3. PLACE ORDER & BILLING
    elif choice == "Place Order & Billing":
        st.subheader("Place an Order")
        customer_name = st.text_input("Customer Name", value="Walk-in Customer")

        item_choice = st.selectbox(
            "Select Item",
            (
                st.session_state.name1,
                st.session_state.name2,
                st.session_state.name3,
                st.session_state.name4,
                st.session_state.name5
            )
        )
        qty_choice = st.selectbox("Select Quantity", (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20))

        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("Add to Order"):
                if item_choice == st.session_state.name1:
                    if st.session_state.picked1:
                        st.warning("Chocolate Cake is already in this order.")
                    elif st.session_state.stock1 == 0:
                        st.error("Chocolate Cake is sold out.")
                    elif qty_choice > st.session_state.stock1:
                        st.error("Not enough stock. Only " + str(st.session_state.stock1) + " left.")
                    else:
                        st.session_state.stock1 -= qty_choice
                        st.session_state.order1 = qty_choice
                        st.session_state.picked1 = True
                        st.success("Added " + str(qty_choice) + " x " + st.session_state.name1)

                elif item_choice == st.session_state.name2:
                    if st.session_state.picked2:
                        st.warning("Cupcake is already in this order.")
                    elif st.session_state.stock2 == 0:
                        st.error("Cupcake is sold out.")
                    elif qty_choice > st.session_state.stock2:
                        st.error("Not enough stock. Only " + str(st.session_state.stock2) + " left.")
                    else:
                        st.session_state.stock2 -= qty_choice
                        st.session_state.order2 = qty_choice
                        st.session_state.picked2 = True
                        st.success("Added " + str(qty_choice) + " x " + st.session_state.name2)

                elif item_choice == st.session_state.name3:
                    if st.session_state.picked3:
                        st.warning("Cookies is already in this order.")
                    elif st.session_state.stock3 == 0:
                        st.error("Cookies is sold out.")
                    elif qty_choice > st.session_state.stock3:
                        st.error("Not enough stock. Only " + str(st.session_state.stock3) + " left.")
                    else:
                        st.session_state.stock3 -= qty_choice
                        st.session_state.order3 = qty_choice
                        st.session_state.picked3 = True
                        st.success("Added " + str(qty_choice) + " x " + st.session_state.name3)

                elif item_choice == st.session_state.name4:
                    if st.session_state.picked4:
                        st.warning("Brownies is already in this order.")
                    elif st.session_state.stock4 == 0:
                        st.error("Brownies is sold out.")
                    elif qty_choice > st.session_state.stock4:
                        st.error("Not enough stock. Only " + str(st.session_state.stock4) + " left.")
                    else:
                        st.session_state.stock4 -= qty_choice
                        st.session_state.order4 = qty_choice
                        st.session_state.picked4 = True
                        st.success("Added " + str(qty_choice) + " x " + st.session_state.name4)

                elif item_choice == st.session_state.name5:
                    if st.session_state.picked5:
                        st.warning("Donuts is already in this order.")
                    elif st.session_state.stock5 == 0:
                        st.error("Donuts is sold out.")
                    elif qty_choice > st.session_state.stock5:
                        st.error("Not enough stock. Only " + str(st.session_state.stock5) + " left.")
                    else:
                        st.session_state.stock5 -= qty_choice
                        st.session_state.order5 = qty_choice
                        st.session_state.picked5 = True
                        st.success("Added " + str(qty_choice) + " x " + st.session_state.name5)

        with col_b:
            if st.button("Clear Cart & Restore Stock"):
                st.session_state.stock1 += st.session_state.order1
                st.session_state.stock2 += st.session_state.order2
                st.session_state.stock3 += st.session_state.order3
                st.session_state.stock4 += st.session_state.order4
                st.session_state.stock5 += st.session_state.order5

                st.session_state.order1 = 0
                st.session_state.order2 = 0
                st.session_state.order3 = 0
                st.session_state.order4 = 0
                st.session_state.order5 = 0
                st.session_state.picked1 = False
                st.session_state.picked2 = False
                st.session_state.picked3 = False
                st.session_state.picked4 = False
                st.session_state.picked5 = False
                st.info("Cart cleared and stock restored.")

        st.markdown("---")
        st.write("**Current Bill Summary**")
        subtotal = (
            st.session_state.order1 * st.session_state.price1
            + st.session_state.order2 * st.session_state.price2
            + st.session_state.order3 * st.session_state.price3
            + st.session_state.order4 * st.session_state.price4
            + st.session_state.order5 * st.session_state.price5
        )

        if subtotal > 0:
            items_text = ""
            if st.session_state.order1 > 0:
                line = st.session_state.name1 + " x " + str(st.session_state.order1) + " = PKR " + str(st.session_state.order1 * st.session_state.price1)
                st.write(line)
                items_text += line + "\n"
            if st.session_state.order2 > 0:
                line = st.session_state.name2 + " x " + str(st.session_state.order2) + " = PKR " + str(st.session_state.order2 * st.session_state.price2)
                st.write(line)
                items_text += line + "\n"
            if st.session_state.order3 > 0:
                line = st.session_state.name3 + " x " + str(st.session_state.order3) + " = PKR " + str(st.session_state.order3 * st.session_state.price3)
                st.write(line)
                items_text += line + "\n"
            if st.session_state.order4 > 0:
                line = st.session_state.name4 + " x " + str(st.session_state.order4) + " = PKR " + str(st.session_state.order4 * st.session_state.price4)
                st.write(line)
                items_text += line + "\n"
            if st.session_state.order5 > 0:
                line = st.session_state.name5 + " x " + str(st.session_state.order5) + " = PKR " + str(st.session_state.order5 * st.session_state.price5)
                st.write(line)
                items_text += line + "\n"

            discount = 0.0
            discount_label = "0%"
            if subtotal >= 5000:
                discount = subtotal * 0.10
                discount_label = "10%"
            elif subtotal >= 3000:
                discount = subtotal * 0.05
                discount_label = "5%"

            final_total = subtotal - discount
            st.write("**Subtotal:** PKR " + str(subtotal))
            st.write("**Discount (" + discount_label + "):** PKR " + str(round(discount, 2)))
            st.write("**Final Total:** PKR " + str(round(final_total, 2)))

            if st.button("Confirm & Generate Bill"):
                st.session_state.sold1 += st.session_state.order1
                st.session_state.sold2 += st.session_state.order2
                st.session_state.sold3 += st.session_state.order3
                st.session_state.sold4 += st.session_state.order4
                st.session_state.sold5 += st.session_state.order5

                st.session_state.total_orders += 1
                st.session_state.total_revenue += final_total
                st.session_state.total_discounts += discount

                clean_customer = customer_name.strip()
                if clean_customer == "":
                    clean_customer = "Walk-in Customer"

                receipt = (
                    "=== BakeSphere Receipt ===\n"
                    + "Order #: " + str(st.session_state.total_orders) + "\n"
                    + "Customer: " + clean_customer + "\n"
                    + "--------------------------\n"
                    + items_text
                    + "--------------------------\n"
                    + "Subtotal: PKR " + str(subtotal) + "\n"
                    + "Discount (" + discount_label + "): PKR " + str(round(discount, 2)) + "\n"
                    + "Final Total: PKR " + str(round(final_total, 2)) + "\n"
                    + "Thank you for visiting!\n"
                )
                st.session_state.last_receipt = receipt
                st.session_state.order_history += (
                    "Order #" + str(st.session_state.total_orders)
                    + " | " + clean_customer
                    + " | Total: PKR " + str(round(final_total, 2))
                    + " (Discount: " + discount_label + ")\n"
                )

                # Reset order for next customer
                st.session_state.order1 = 0
                st.session_state.order2 = 0
                st.session_state.order3 = 0
                st.session_state.order4 = 0
                st.session_state.order5 = 0
                st.session_state.picked1 = False
                st.session_state.picked2 = False
                st.session_state.picked3 = False
                st.session_state.picked4 = False
                st.session_state.picked5 = False

                st.success("Bill confirmed! Total charged: PKR " + str(round(final_total, 2)))
        else:
            st.info("No items added to the current order yet.")

        if st.session_state.last_receipt != "":
            st.markdown("---")
            st.write("**Latest Receipt**")
            st.text(st.session_state.last_receipt)
            st.download_button(
                label="Download Receipt (.txt)",
                data=st.session_state.last_receipt,
                file_name="bakesphere_receipt.txt",
                mime="text/plain"
            )

    # 4. ORDER HISTORY
    elif choice == "Order History":
        st.subheader("Order History")
        if st.session_state.order_history == "":
            st.info("No completed orders yet in this session.")
        else:
            st.text(st.session_state.order_history)

    # 5. RESTOCK ITEMS (MAX 100)
    elif choice == "Restock Items":
        st.subheader("Restock Items (Max 100)")
        restock_item = st.selectbox(
            "Select Item to Restock",
            (
                st.session_state.name1,
                st.session_state.name2,
                st.session_state.name3,
                st.session_state.name4,
                st.session_state.name5
            )
        )
        add_qty = st.selectbox("Select Quantity to Add", (5, 10, 15, 20, 25, 30, 50))

        if st.button("Restock"):
            if restock_item == st.session_state.name1:
                if st.session_state.stock1 + add_qty > 100:
                    st.error("Cannot exceed max stock of 100.")
                else:
                    st.session_state.stock1 += add_qty
                    st.success("Updated stock: " + str(st.session_state.stock1))

            elif restock_item == st.session_state.name2:
                if st.session_state.stock2 + add_qty > 100:
                    st.error("Cannot exceed max stock of 100.")
                else:
                    st.session_state.stock2 += add_qty
                    st.success("Updated stock: " + str(st.session_state.stock2))

            elif restock_item == st.session_state.name3:
                if st.session_state.stock3 + add_qty > 100:
                    st.error("Cannot exceed max stock of 100.")
                else:
                    st.session_state.stock3 += add_qty
                    st.success("Updated stock: " + str(st.session_state.stock3))

            elif restock_item == st.session_state.name4:
                if st.session_state.stock4 + add_qty > 100:
                    st.error("Cannot exceed max stock of 100.")
                else:
                    st.session_state.stock4 += add_qty
                    st.success("Updated stock: " + str(st.session_state.stock4))

            elif restock_item == st.session_state.name5:
                if st.session_state.stock5 + add_qty > 100:
                    st.error("Cannot exceed max stock of 100.")
                else:
                    st.session_state.stock5 += add_qty
                    st.success("Updated stock: " + str(st.session_state.stock5))

    # 6. UPDATE PRICES
    elif choice == "Update Prices":
        st.subheader("Update Item Prices")
        price_item = st.selectbox(
            "Select Item",
            (
                st.session_state.name1,
                st.session_state.name2,
                st.session_state.name3,
                st.session_state.name4,
                st.session_state.name5
            )
        )
        new_price = st.number_input("Enter New Price (PKR)", min_value=1, value=300, step=10)

        if st.button("Update Price"):
            if price_item == st.session_state.name1:
                st.session_state.price1 = int(new_price)
            elif price_item == st.session_state.name2:
                st.session_state.price2 = int(new_price)
            elif price_item == st.session_state.name3:
                st.session_state.price3 = int(new_price)
            elif price_item == st.session_state.name4:
                st.session_state.price4 = int(new_price)
            elif price_item == st.session_state.name5:
                st.session_state.price5 = int(new_price)
            st.success(price_item + " price updated to PKR " + str(int(new_price)))

    # 7. SALES REPORT
    elif choice == "Sales Report":
        st.subheader("Sales Report")
        avg_order = 0.0
        if st.session_state.total_orders > 0:
            avg_order = st.session_state.total_revenue / st.session_state.total_orders

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Orders", str(st.session_state.total_orders))
        col2.metric("Revenue", "PKR " + str(round(st.session_state.total_revenue, 2)))
        col3.metric("Avg Order", "PKR " + str(round(avg_order, 2)))
                col4.metric("Discounts", "PKR " + str(round(st.session_state.total_discounts, 2)))

        st.markdown("---")
        st.write("**Units Sold Bar Chart (`#`)**")

        bar1 = ""
        for i in range(st.session_state.sold1):
            bar1 += "#"
        bar2 = ""
        for i in range(st.session_state.sold2):
            bar2 += "#"
        bar3 = ""
        for i in range(st.session_state.sold3):
            bar3 += "#"
        bar4 = ""
        for i in range(st.session_state.sold4):
            bar4 += "#"
        bar5 = ""
        for i in range(st.session_state.sold5):
            bar5 += "#"

        st.text(st.session_state.name1 + " (" + str(st.session_state.sold1) + "): " + bar1)
        st.text(st.session_state.name2 + " (" + str(st.session_state.sold2) + "): " + bar2)
        st.text(st.session_state.name3 + " (" + str(st.session_state.sold3) + "): " + bar3)
        st.text(st.session_state.name4 + " (" + str(st.session_state.sold4) + "): " + bar4)
        st.text(st.session_state.name5 + " (" + str(st.session_state.sold5) + "): " + bar5)

        best_name = "None yet"
        best_qty = 0
        if st.session_state.sold1 > best_qty:
            best_qty = st.session_state.sold1
            best_name = st.session_state.name1
        if st.session_state.sold2 > best_qty:
            best_qty = st.session_state.sold2
            best_name = st.session_state.name2
        if st.session_state.sold3 > best_qty:
            best_qty = st.session_state.sold3
            best_name = st.session_state.name3
        if st.session_state.sold4 > best_qty:
            best_qty = st.session_state.sold4
            best_name = st.session_state.name4
        if st.session_state.sold5 > best_qty:
            best_qty = st.session_state.sold5
            best_name = st.session_state.name5

        least_name = st.session_state.name1
        least_qty = st.session_state.sold1
        if st.session_state.sold2 < least_qty:
            least_qty = st.session_state.sold2
            least_name = st.session_state.name2
        if st.session_state.sold3 < least_qty:
            least_qty = st.session_state.sold3
            least_name = st.session_state.name3
        if st.session_state.sold4 < least_qty:
            least_qty = st.session_state.sold4
            least_name = st.session_state.name4
        if st.session_state.sold5 < least_qty:
            least_qty = st.session_state.sold5
            least_name = st.session_state.name5

        st.markdown("---")
        st.success("Best Seller: " + best_name + " (" + str(best_qty) + " units sold)")
        st.info("Least Selling: " + least_name + " (" + str(least_qty) + " units sold)")

