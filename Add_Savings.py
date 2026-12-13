import streamlit as st
import os
import base64
import streamlit.components.v1 as components
from datetime import date

from database import add_saving
from theme import set_background, require_login


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Add Saving",
    page_icon="🏦",
    layout="wide"
)


# =====================================================
# BACKGROUND
# =====================================================

set_background("images/add_saving_background.png")


# =====================================================
# LOGIN CHECK
# =====================================================

require_login()

username = st.session_state.get("username", "")


# =====================================================
# TITLE
# =====================================================

st.title("🏦 Add Saving")
st.caption("SAVE TODAY • BUILD YOUR FUTURE")

st.divider()


# =====================================================
# FINANCIAL FLOW
# =====================================================

flow = [
    ("💰", "Income"),
    ("💸", "Expenses"),
    ("🏦", "Savings"),
    ("📊", "Analysis"),
    ("🤖", "Prediction"),
    ("🎯", "Goals")
]

flow_cols = st.columns(6)

for col, (icon, label) in zip(flow_cols, flow):
    with col:
        st.markdown(f"### {icon}")
        st.caption(label)


st.divider()


# =====================================================
# SAVING DETAILS
# =====================================================

st.subheader("📝 Saving Details")

st.caption(
    "Record your savings and build better financial habits."
)

col1, col2 = st.columns(2, gap="large")


# =====================================================
# LEFT SIDE
# =====================================================

with col1:

    saving_date = st.date_input(
        "📅 Saving Date",
        value=date.today()
    )

    saving_type = st.selectbox(
        "🏷️ Saving Type",
        [
            "General Saving",
            "Gold",
            "Stock Market",
            "Bank Deposit",
            "Emergency Fund",
            "Other"
        ]
    )


# =====================================================
# RIGHT SIDE
# =====================================================

with col2:

    amount = st.number_input(
        "💰 Saving Amount",
        min_value=0.0,
        step=100.0,
        format="%.2f"
    )

    description = st.text_area(
        "📝 Description",
        placeholder="Example: Monthly saving, emergency fund...",
        height=120
    )


st.divider()


# =====================================================
# SAVING PREVIEW
# =====================================================

st.subheader("👀 Saving Preview")

preview_col1, preview_col2, preview_col3 = st.columns(3)

with preview_col1:
    st.metric(
        "Saving Type",
        saving_type
    )

with preview_col2:
    st.metric(
        "Amount",
        f"₹{amount:,.2f}"
    )

with preview_col3:
    st.metric(
        "Date",
        saving_date.strftime("%d %b %Y")
    )


st.divider()


# =====================================================
# ADD SAVING
# =====================================================

if st.button(
    "🏦 Add Saving",
    use_container_width=True
):

    if amount <= 0:

        st.warning(
            "Please enter a valid saving amount."
        )

    else:

        # =================================================
        # SAVE TO DATABASE
        # =================================================

        add_saving(
            username,
            saving_date,
            saving_type,
            amount,
            description
        )

        st.success(
            "Saving added successfully! 🎉"
        )


        # =================================================
        # GIF PATH
        # =================================================

        project_folder = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        gif_path = os.path.join(
            project_folder,
            "saving_celebration_animation.gif"
        )


        # =================================================
        # DISPLAY GIF
        # =================================================

        if os.path.isfile(gif_path):

            try:

                with open(gif_path, "rb") as gif_file:

                    gif_data = base64.b64encode(
                        gif_file.read()
                    ).decode("utf-8")


                html_code = f"""
                <!DOCTYPE html>

                <html>

                <body style="
                    margin: 0;
                    padding: 0;
                    background: transparent;
                    text-align: center;
                ">

                    <img
                        src="data:image/gif;base64,{gif_data}"
                        style="
                            width: 500px;
                            max-width: 100%;
                            border-radius: 18px;
                            display: block;
                            margin: 20px auto;
                        "
                    >

                </body>

                </html>
                """


                components.html(
                    html_code,
                    height=400,
                    scrolling=False
                )


                # =================================================
                # MESSAGE
                # =================================================

                st.markdown(
                    """
                    <div style="
                        text-align: center;
                        margin-top: 5px;
                        margin-bottom: 25px;
                        font-size: 26px;
                        font-weight: 900;
                    ">
                        🪙 Great job! You saved money! ⭐
                    </div>
                    """,
                    unsafe_allow_html=True
                )


            except Exception as e:

                st.error(
                    "❌ GIF could not be displayed."
                )

                st.info(
                    f"Error: {e}"
                )


        else:

            st.error(
                "❌ GIF file not found!"
            )

            st.info(
                f"Expected GIF location: {gif_path}"
            )