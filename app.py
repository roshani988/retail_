import streamlit as st
import pandas as pd
import numpy as np
import joblib

# =========================
# Page Configuration
# =========================

st.set_page_config(
    page_title="Shopper Spectrum",
    page_icon="🛒",
    layout="wide"
)

# =========================
# Load Models
# =========================

kmeans = joblib.load("kmeans_model.pkl")
scaler = joblib.load("scaler.pkl")
similarity_df = joblib.load("similarity.pkl")

# =========================
# Title
# =========================

st.title("🛒 Shopper Spectrum")
st.subheader("Customer Segmentation & Product Recommendation System")

# =========================
# Sidebar
# =========================

menu = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Home",
        "🎯 Product Recommendation",
        "👥 Customer Segmentation"
    ]
)

# =========================
# HOME PAGE
# =========================

if menu == "🏠 Home":

    st.markdown("""
    ### Welcome to Shopper Spectrum

    This application provides:

    ✅ Product Recommendation System

    ✅ Customer Segmentation using RFM Analysis

    ---
    
    #### Customer Segments

    ⭐ High Value

    👍 Regular

    🛒 Occasional

    ⚠️ At Risk

    ---
    
    Built with:
    
    - Machine Learning
    - KMeans Clustering
    - Collaborative Filtering
    - Streamlit
    """)

# =========================
# PRODUCT RECOMMENDATION
# =========================

elif menu == "🎯 Product Recommendation":

    st.header("🎯 Product Recommendation System")

    product_name = st.text_input(
        "Enter Product Name"
    )

    def recommend_products(product_name, n=5):

        product_name = product_name.upper()

        products = similarity_df.index

        matched_products = [
            p for p in products
            if product_name in str(p).upper()
        ]

        if len(matched_products) == 0:
            return None

        selected_product = matched_products[0]

        recommendations = (
            similarity_df[selected_product]
            .sort_values(ascending=False)
            .iloc[1:n+1]
        )

        return recommendations.index.tolist()

    if st.button("Get Recommendations"):

        recommendations = recommend_products(product_name)

        if recommendations is None:

            st.error("Product Not Found")

        else:

            st.success("Top 5 Recommended Products")

            for i, product in enumerate(recommendations, start=1):

                st.markdown(
                    f"**{i}. {product}**"
                )

# =========================
# CUSTOMER SEGMENTATION
# =========================

elif menu == "👥 Customer Segmentation":

    st.header("👥 Customer Segmentation")

    recency = st.number_input(
        "Recency (Days)",
        min_value=0.0
    )

    frequency = st.number_input(
        "Frequency",
        min_value=0.0
    )

    monetary = st.number_input(
        "Monetary Value",
        min_value=0.0
    )

    if st.button("Predict Segment"):

        # Apply same preprocessing used during training

        input_data = np.array([
            [
                np.log1p(recency),
                np.log1p(frequency),
                np.log1p(monetary)
            ]
        ])

        input_scaled = scaler.transform(input_data)

        cluster = kmeans.predict(input_scaled)[0]

        segment_mapping = {
            0: "High Value ⭐",
            1: "At Risk ⚠️",
            2: "Occasional 🛒",
            3: "Regular 👍"
        }

        segment = segment_mapping.get(
            cluster,
            "Unknown"
        )

        st.success(
            f"Predicted Segment: {segment}"
        )

        if cluster == 0:

            st.info(
                "This customer is highly valuable and spends frequently."
            )

        elif cluster == 1:

            st.warning(
                "This customer is at risk of churn."
            )

        elif cluster == 2:

            st.info(
                "This customer purchases occasionally."
            )

        elif cluster == 3:

            st.info(
                "This customer is a regular buyer."
            )