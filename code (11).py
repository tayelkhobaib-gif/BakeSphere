import streamlit as st

st.set_page_config(page_title="BakeSphere - Bakery Management", page_icon="🧁", layout="centered")

# Light pink bakery theme styling (overrides dark mode black boxes)
st.markdown(
    """
    <style>
    .stApp {
        background-color: #FFF0F5;
        color: #4A1C2F;
    }
    header[data-testid="stHeader"] {
        background-color: #FFF0F5;
    }
    section[data-testid="stSidebar"] {
        background-color: #FFE4EC;
    }
    label, .stTextInput label, .stSelectbox label, .stNumberInput label {
        color: #4A1C2F !important;
        font-weight: 600 !important;
    }
    /* Forces the entire outer box of text inputs & password boxes to white */
    div[data-baseweb="input"],
    div[data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border: 1px solid #F4C2D7 !important;
        border-radius: 8px !important;
    }
    .stTextInput input,
    .stNumberInput input {
        background-color: #FFFFFF !important;
        color: #4A1C2F !important;
        caret-color: #D81B60 !important;
    }
    /* Password eye icon color */
    div[data-baseweb="input"] button {
        background-color: #FFFFFF !important;
        color: #4A1C2F !important;
    }
    /* Dropdown boxes */
    div[data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        color: #4A1C2F !important;
        border: 1px solid #F4C2D7 !important;
        border-radius: 8px !important;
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
            st.success("Account created! Please log in
