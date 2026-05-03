"""Streamlit dashboard."""

import streamlit as st

from shared.cache import get_cache

st.set_page_config(page_title="Data Dashboard", page_icon="", layout="wide")

st.title("Data Engineering Dashboard")

tab1, tab2 = st.tabs(["Home", "Cache"])

with tab1:
    st.markdown("## Welcome")
    st.markdown("""
    - **API**: http://localhost:8000/docs
    - **Redis**: localhost:6379
    """)

    if st.button("Check Redis"):
        cache = get_cache()
        if cache.ping():
            st.success("Redis connected!")
        else:
            st.error("Redis not connected")

with tab2:
    st.markdown("## Cache Manager")

    col1, col2 = st.columns(2)

    with col1:
        key = st.text_input("Key", value="test")
        val = st.text_input("Value", value="test_value")

        if st.button("Set"):
            cache = get_cache()
            if cache.set(key, val, 60):
                st.success("Cached!")
            else:
                st.error("Failed")

    with col2:
        if st.button("Get"):
            cache = get_cache()
            v = cache.get(key)
            st.info(f"Value: {v}" if v else "Not found")

        if st.button("Delete"):
            cache = get_cache()
            cache.delete(key)
            st.warning("Deleted")


