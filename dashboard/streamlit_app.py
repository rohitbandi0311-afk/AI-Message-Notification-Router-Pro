import streamlit as st
from models.priority_engine import PriorityEngine

engine = PriorityEngine()

st.set_page_config(
    page_title="AI Message Notification Router Pro",
    page_icon="📩",
    layout="wide"
)

st.title("📩 AI Message Notification Router Pro")
st.caption("AI-powered WhatsApp Message Classification")

st.divider()

message = st.text_area(
    "💬 Enter WhatsApp Message",
    height=150,
    placeholder="Example: Meeting tomorrow at 10 AM..."
)

if st.button("🚀 Analyze Message", use_container_width=True):

    if message.strip() == "":
        st.warning("Please enter a message.")

    else:

        result = engine.predict(message)

        c1, c2, c3 = st.columns(3)

        c1.metric("Priority", result["priority"])
        c2.metric("Confidence", f"{result['score']*100:.0f}%")
        c3.metric("Alert Color", result["color"])

        st.divider()

        if result["priority"] == "High":
            st.error("🚨 High Priority Message")

        elif result["priority"] == "Spam":
            st.warning("🚫 Spam Message")

        else:
            st.success("✅ Normal Message")

        st.subheader("📩 Original Message")

        st.info(message)