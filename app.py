import streamlit as st
import requests
from bs4 import BeautifulSoup
import time
import os

# Initialize session state
if 'reports' not in st.session_state:
    st.session_state.reports = {}

# UI Configuration
st.set_page_config(page_title="ProductInsight", page_icon="🔍", layout="centered")
st.title("🔍 ProductInsight Explorer")
st.caption("AI-powered product research assistant")

# Product Input Section
with st.form("research_form"):
    product = st.text_input("Enter product name (e.g., 'iPhone 15 Pro', 'Llama 3')", "")
    compare_product = st.text_input("(Optional) Compare with another product", "")
    submitted = st.form_submit_button("Research Product")
    
if submitted:
    if not product:
        st.warning("Please enter a product name")
        st.stop()
    
    # Verify product existence (simulated)
    with st.spinner(f"Verifying {product}..."):
        time.sleep(1.5)
        if product.lower() in ["fake product", "unknown", "test"]:
            st.error(f"❌ Product '{product}' not found. Try a different name.")
            st.stop()
    
    # Research process
    with st.status(f"Researching {product}...", expanded=True) as status:
        st.write("🔎 Searching trusted sources")
        time.sleep(1)
        
        st.write("📊 Analyzing product details")
        time.sleep(1.2)
        
        st.write("🧠 Evaluating pros/cons")
        time.sleep(0.8)
        
        if compare_product:
            st.write(f"🆚 Comparing with {compare_product}")
            time.sleep(1)
        
        st.write("📝 Generating report")
        time.sleep(0.5)
        status.update(label="Research complete!", state="complete", expanded=False)
    
    # Sample report data (real implementation would use scraped data)
    report = {
        "description": f"{product} is a cutting-edge product that combines innovative technology with user-friendly design.",
        "price": "$799-$1199" if "phone" in product.lower() else "Open source",
        "rating": 8.7,
        "sentiment": 0.85,
        "score": 9.2,
        "pros": [
            "Excellent performance",
            "Long battery life",
            "High-quality camera system",
            "Sleek design"
        ],
        "cons": [
            "Premium price point",
            "Limited customization options",
            "Proprietary accessories required"
        ],
        "sources": ["Amazon", "TechRadar", "Reddit", "Official Website"]
    }
    
    if compare_product:
        comp_report = report.copy()
        comp_report["rating"] = 7.8
        comp_report["score"] = 8.0
        comp_report["pros"] = ["More affordable", "Wider accessory compatibility"]
        comp_report["cons"] = ["Slower performance", "Shorter software support"]
    
    # Display report
    st.subheader(f"Report: {product}")
    st.divider()
    
    with st.container():
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Description:**\n{report['description']}")
            st.markdown(f"**Price:** {report['price']}")
            st.markdown(f"**Our Score:** {report['score']}/10 ⭐️")
        
        with col2:
            st.markdown(f"**Rating:** {report['rating']}/10")
            st.markdown(f"**Sentiment:** {report['sentiment']:.0%} positive")
    
    # Comparison section
    if compare_product:
        st.divider()
        st.subheader(f"Comparison: {product} vs {compare_product}")
        
        st.markdown(f"**{product} Score:** {report['score']}/10 vs **{compare_product} Score:** {comp_report['score']}/10")
        
        with st.expander("Detailed Comparison"):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"#### ✅ {product} Pros")
for pro in report['pros']:
                    st.markdown(f"- {pro}")
                
                st.markdown(f"#### ❌ {product} Cons")
                for con in report['cons']:
                    st.markdown(f"- {con}")
            
            with col2:
                st.markdown(f"#### ✅ {compare_product} Pros")
                for pro in comp_report['pros']:
                    st.markdown(f"- {pro}")
                
                st.markdown(f"#### ❌ {compare_product} Cons")
                for con in comp_report['cons']:
                    st.markdown(f"- {con}")
    
    # Sources section
    st.divider()
    st.subheader("Sources")
    st.caption("Data collected from:")
    sources_cols = st.columns(4)
    for i, source in enumerate(report['sources']):
        sources_cols[i % 4].button(source, use_container_width=True)
    
    # Save report to session
    st.session_state.reports[product] = report
    if compare_product:
        st.session_state.reports[compare_product] = comp_report

# History section
if st.session_state.reports:
    st.divider()
    st.subheader("Research History")
    for product_name, report in st.session_state.reports.items():
        with st.expander(f"{product_name} ({report['score']}/10)"):
            st.markdown(f"**Price:** {report['price']}")
            st.markdown(f"**Rating:** {report['rating']}/10")
            st.progress(report['sentiment'], text=f"Sentiment: {report['sentiment']:.0%}")


