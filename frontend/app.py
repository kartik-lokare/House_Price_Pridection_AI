import os
import requests
import streamlit as st

BACKEND_URL = os.getenv(
    "BACKEND_URL",
    "http://localhost:8000"
)

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 House Price Prediction")

st.write(
    "Enter the house details to predict its estimated price."
)


with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        rooms = st.number_input(
            "Rooms (scaled)",
            min_value=1,
            max_value=16,
            value=4
        )

        distance = st.number_input(
            "Distance (scaled)",
            min_value=0.0,
            max_value=48.1,
            value=2.5
        )

        postcode = st.number_input(
            "Postcode (scaled)",
            min_value=3000,
            max_value=3978,
            value=3067
        )

    with col2:

        landsize = st.number_input(
            "Landsize (scaled)",
            min_value=0,
            max_value=433014,
            value=120
        )

        bathroom = st.number_input(
            "Bathroom (scaled)",
            min_value=0,
            max_value=12,
            value=1
        )

        region = st.selectbox(
            "Region(Optional)",
            [
                "Other region",
                "Southern Metropolitan"
            ]
        )

    submit = st.form_submit_button(
        "Predict House Price"
    )


if submit:

    input_data = {

        "rooms": rooms,
        "distance": distance,
        "postcode": postcode,
        "landsize": landsize,

        "southern_metropolitan": (
            1 if region == "Southern Metropolitan" else 0
        ),

        "bathroom": bathroom
    }

    try:

        response = requests.post(
            f"{BACKEND_URL}/predict",
            json=input_data,
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction Successful!")

            st.metric(
                "Predicted House Price",
                f"AUD ${result['predicted_price']:,.2f}"
            )

        else:

            st.error(response.text)

    except requests.RequestException as error:

        st.error(f"Backend connection failed: {error}")


st.divider()

st.caption(
    "House Price Prediction | Random Forest Regression"
)