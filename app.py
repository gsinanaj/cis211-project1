"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("My Learning Portfolio")
    st.write("""
    Welcome to my portfolio. I created this website to demonstrate
    what I have learned throughout CIS 211. As a business student,
    I am interested in how technology can be used in the business
    world. This portfolio includes examples of my previous coursework
    and an interactive event planner. My goal is to continue developing
    my understanding of Python and learn how programming can be used
    to solve everyday problems.
    """)

    st.header("My Skills")

    skills = ["Python", "Streamlit", "Data Visualization", "Web Development"]

    # Display each skill from the list.
    for skill in skills:
        st.write("- " + skill)

    st.header("My Profile")

    profile = {
        "Alias": "GS",
        "Major": "Business Management",
        "Career Interest": "Sports Agency"
    }

    # Display each profile detail using its label.
    for label, value in profile.items():
        st.write(label + ": " + value)


def coursework_page():
    st.title("My Coursework")

    st.header("Lab 4 - Campus Basketball Club")

    st.write("""
    For Lab 4, I created a website for a campus basketball club
    using Python and Streamlit. I used lists and dictionaries
    to organize and display information about the club.
    This assignment helped me understand how loops can be used
    to display multiple items on a website.
    """)

    st.header("Lab 5 - Bright Bakery Order Calculator")

    st.write("""
    For Lab 5, I created an interactive order calculator for
    a fictional bakery. I used functions and conditional
    statements to calculate the total cost of an order.
    This assignment helped me understand how changing user
    inputs can affect the results displayed on a website.
    """)


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings or payments.")
    with st.expander("How this estimate works"):
        st.write("Events with 50 or more attendees receive a 10% discount on refreshments.")
        st.write("The room fee remains the same regardless of attendance.")
        st.write("A remaining balance of zero means the event is within budget.")
    attendees = st.number_input("Attendees", min_value=1,
                                max_value=200, value=20, step=1)

    package = st.selectbox("Refreshment package",
                           list(REFRESHMENT_PRICES.keys()))

    room = st.selectbox("Room", list(ROOM_FEES.keys()))

    budget = st.number_input("Budget ($)", min_value=0.0,
                             max_value=2000.0, value=100.0,
                             step=0.01, format="%.2f")

    show_chart = st.checkbox("Show cost chart", value=True)

    result = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, result["total"])

    st.header("Cost Breakdown")

    st.write(f"Refreshment subtotal: ${result['subtotal']:.2f}")
    st.write(f"Discount: ${result['discount']:.2f}")
    st.write(f"Room fee: ${result['room_fee']:.2f}")

    st.metric("Total estimate", f"${result['total']:.2f}")
    st.write(f"Remaining budget: ${remaining:.2f}")

    # A zero balance means the event is still within budget.
    if remaining >= 0:
        st.success("Within budget")
    else:
        st.error("Over budget")

    components = {
        "Component": ["Refreshments after discount", "Room"],
        "Cost ($)": [
            round(result["subtotal"] - result["discount"], 2),
            result["room_fee"]
        ]
    }

    st.dataframe(components, hide_index=True)

    # The checkbox hides the chart without hiding the table.
    if show_chart:
        st.bar_chart(components, x="Component", y="Cost ($)")


# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
