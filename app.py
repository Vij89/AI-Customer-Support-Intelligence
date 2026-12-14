
import streamlit as st
import pandas as pd
import plotly.express as px
from ai_engine import ask_data_ai

# 1. Page configuration (must come first)
st.set_page_config(
    page_title="AI Customer Support Intelligence",
    page_icon="🤖",
    layout="wide"
)

# 2. Futuristic AI design
st.markdown("""
<style>
.stApp {
    background: #080F20;
    color: white;
}
h1, h2, h3, p, label {
    color: white !important;
}
div[data-testid="stMetric"] {
    background: #14233D;
    border: 1px solid #245A91;
    padding: 15px;
    border-radius: 12px;
}
section[data-testid="stSidebar"] {
    background: #101B30;
}
.stButton button {
    background: #087CF0;
    color: white;
    border-radius: 8px;
}
/* Chatbot input text */
.stChatInput textarea {
    color: black !important;
    background: white !important;
    caret-color: black !important;
}

/* Chatbot placeholder */
.stChatInput textarea::placeholder {
    color: #555 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: #14233D;
    color: white;
    border: 1px solid #245A91;
    border-radius: 10px;
    padding: 10px;
}

[data-testid="stFileUploader"] label,
[data-testid="stFileUploader"] small {
    color: white !important;
}

/* Upload button */
[data-testid="stFileUploader"] button {
    background: #087CF0 !important;
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

# 3. Sidebar navigation and upload
# Sidebar navigation and upload
st.sidebar.title("🤖 AI Support")

st.sidebar.markdown(
    "<p style='color:#38BDF8;'>Customer Intelligence Platform</p>",
    unsafe_allow_html=True
)

st.sidebar.header("Upload Customer Data")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx"]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
    """
    <div style="text-align:center; padding:10px;">
        <b style="color:#38BDF8; font-size:17px;">
            Vijay Tiwari
        </b>
        <p style="color:#B8C7DC; font-size:12px;">
            Created & Developed by
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# 4. Load uploaded or sample data
if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    st.sidebar.success("File uploaded successfully!")

else:
    data = {
        "Ticket_ID": [101, 102, 103, 104, 105, 106],
        "Category": [
            "Payment", "Delivery", "Refund",
            "Technical", "Payment", "Delivery"
        ],
        "Sentiment": [
            "Negative", "Positive", "Negative",
            "Neutral", "Negative", "Positive"
        ],
        "Priority": [
            "High", "Low", "High", "Medium", "High", "Low"
        ],
        "Status": [
            "Open", "Closed", "Open",
            "In Progress", "Open", "Closed"
        ]
    }

    df = pd.DataFrame(data)

# 5. Header
st.title("🤖 AI CUSTOMER SUPPORT INTELLIGENCE")
st.caption("Intelligent Analytics | AI Insights | Customer Experience")

# 6. Navigation
page = st.sidebar.radio(
    "Select Module",
    ["Dashboard", "Customer Tickets", "AI Assistant"]
)


# Professional Dashboard
if page == "Dashboard":

    st.markdown("## Welcome to your AI Dashboard")
    st.caption("Monitor customer complaints, performance and service quality.")

    # KPI Cards
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Tickets", len(df))
    col2.metric("Open Tickets", (df["Status"] == "Open").sum())
    col3.metric("High Priority", (df["Priority"] == "High").sum())
    col4.metric("Negative Sentiment", (df["Sentiment"] == "Negative").sum())

    st.divider()

    # Charts
    left, right = st.columns(2)

    with left:
        st.subheader("Complaint Categories")
        category_data = df["Category"].value_counts().reset_index()
        category_data.columns = ["Category", "Tickets"]

        fig = px.bar(
            category_data,
            x="Category",
            y="Tickets",
            template="plotly_dark",
            color_discrete_sequence=["#38BDF8"],
            title="Tickets by Category"
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Customer Sentiment")
        sentiment_data = df["Sentiment"].value_counts().reset_index()
        sentiment_data.columns = ["Sentiment", "Tickets"]

        fig = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Tickets",
            hole=0.55,
            template="plotly_dark",
            title="Sentiment Distribution"
        )
        st.plotly_chart(fig, use_container_width=True)

    # Recent tickets
    st.subheader("Customer Ticket Records")
    st.dataframe(df.head(10), use_container_width=True)
