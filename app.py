import streamlit as st
import pandas as pd
from google import genai
from dotenv import load_dotenv
import os

# ----------------------------
# Load Gemini API
# ----------------------------
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# ----------------------------
# Load Product Catalogue
# ----------------------------
df = pd.read_excel("data/Synthetic_boAt_Catalogue_150.xlsx")

# ----------------------------
# Streamlit UI
# ----------------------------
st.set_page_config(
    page_title="boAt AI Catalogue Management Assistant",
    page_icon="🎧",
    layout="wide"
)

st.title("🎧 boAt AI Catalogue Management Assistant")
st.markdown("### AI-powered Product Catalogue Optimization System")

st.write(
    """
This AI assistant helps optimize boAt product listings for different
e-commerce marketplaces by generating marketplace-specific content,
SEO keywords and listing improvements using Gemini AI.
"""
)

st.divider()

# ----------------------------
# Product Selection
# ----------------------------

# Create SKU + Product display
df["Display"] = df["SKU"] + " | " + df["Product Name"]

selected_product = st.selectbox(
    "Select Product",
    df["Display"]
)

product = df[df["Display"] == selected_product].iloc[0]

product_name = product["Product Name"]

master_title = product["Master Product Title"]

description = product["Description"]

features = product["Key Features"]

specifications = product["Technical Specifications"]

seo_keywords = product["SEO Keywords"]

marketplace_tags = product["Marketplace Tags"]


st.text_input(
    "Product Name",
    value=product_name,
    disabled=True
)

st.text_input(
    "Master Product Title",
    value=master_title,
    disabled=True
)
st.text_area(
    "Master Product Description",
    value=description,
    height=140,
    disabled=True
)

st.text_area(
    "Key Features",
    value=features,
    height=150,
    disabled=True
)

st.text_area(
    "Technical Specifications",
    value=specifications,
    height=140,
    disabled=True
)

st.text_input(
    "SEO Keywords",
    value=seo_keywords,
    disabled=True
)

st.text_input(
    "Marketplace Tags",
    value=marketplace_tags,
    disabled=True
)

marketplace = st.selectbox(
    "Target Marketplace",
    [
        "Amazon",
        "Flipkart",
        "Myntra",
        "Blinkit",
        "Zepto",
        "Noon UAE"
    ]
)

st.divider()
st.info(
    """
### Workflow

📂 Load Master Catalogue

⬇

🎧 Select Product

⬇

🤖 Gemini AI Optimizes Listing

⬇

🛒 Marketplace Ready Output
"""
)
st.write("### 📊 Catalogue Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("SKU", product["SKU"])

with col2:
    st.metric("Category", product["Category"])

with col3:
    st.metric("MRP", f"₹{product['MRP (INR)']}")
# ----------------------------
# AI Button
# ----------------------------

if st.button("🚀 Generate Optimized Listing"):

    prompt = f"""
You are an AI Catalogue Management Assistant developed for boAt Lifestyle.

Your role is to optimize a master product catalogue into a marketplace-ready product listing for different e-commerce platforms.

The selected marketplace is:

{marketplace}

Use ONLY the information below.

----------------------------------------
PRODUCT INFORMATION
----------------------------------------

Product Name:
{product_name}

Master Product Title:
{master_title}

Product Description:
{description}

Key Features:
{features}

Technical Specifications:
{specifications}

Existing SEO Keywords:
{seo_keywords}

Existing Marketplace Tags:
{marketplace_tags}

----------------------------------------

Your objectives are to act as an AI Catalogue Management Assistant.

Analyse the master catalogue and optimize it specifically for the selected marketplace.

Ensure that the output follows marketplace best practices and improves discoverability while maintaining factual accuracy.

Generate the following:

1. Generate an optimized marketplace-specific product title.

2. Rewrite the product description professionally.

3. Generate optimized bullet points.

4. Improve SEO Keywords.

5. Improve Marketplace Tags.

6. Validate title length according to the selected marketplace.

7. Check catalogue consistency.

8. Identify missing specifications.

9. Predict any marketplace rejection issues.

10. Provide a Publishing Readiness Score out of 100.

11. Suggest improvements.

12. Generate the Final Ready-to-Publish Marketplace Listing.

Format the answer using the following headings:

## Optimized Product Title

## Product Description

## Bullet Points

## SEO Keywords

## Marketplace Tags

## Character Validation

## Consistency Check

## Missing Information

## Marketplace Compliance

## Publishing Readiness Score

## Final Marketplace Listing

Do not invent specifications.

Only optimize the provided information.
"""

    with st.spinner("🤖 AI is analysing the product catalogue and generating a marketplace-ready listing..."):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

    st.success("✅ Catalogue Optimized Successfully!")

    st.metric("AI Model", "Gemini 2.5 Flash")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Marketplace", marketplace)

    with col2:
        st.metric("Product", product_name)

    with col3:
        st.metric("Status", "Ready to Publish")

    st.subheader("📦 Optimized Marketplace Listing")

    st.markdown(response.text)
    
    st.download_button(
        label="⬇ Download Listing",
        data=response.text,
        file_name=f"{product_name}_{marketplace}_Listing.txt"
    )