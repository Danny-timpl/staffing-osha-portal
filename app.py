import pandas as pd
import streamlit as st
import plotly.express as px

EXCEL_PATH = '~Data Entry_OSHA Annual Report_2025.xlsx'

@st.cache_data
def load_data():
    return pd.read_excel(EXCEL_PATH, sheet_name=0)

df = load_data()

st.set_page_config(page_title="OSHA Portal", layout="wide")
st.title("📋 OSHA Annual Report Portal")

# 탭 구성
tab1, tab2 = st.tabs(["📑 Table View", "📊 Dashboard"])

# Tab 1: 테이블 뷰
with tab1:
    st.sidebar.header("🔍 Filter Options")
    keyword = st.sidebar.text_input("Keyword Search")
    branch = st.sidebar.selectbox("Filter by Branch", [""] + sorted(df['Branch'].dropna().unique()))

    filtered = df.copy()
    if keyword:
        filtered = filtered[filtered.apply(lambda row: keyword.lower() in str(row).lower(), axis=1)]
    if branch:
        filtered = filtered[filtered['Branch'] == branch]

    st.markdown(f"### Showing {len(filtered)} result(s)")
    st.dataframe(filtered, use_container_width=True)

# Tab 2: 대시보드
with tab2:
    st.subheader("🔢 Incident Count by Branch")
    if 'Branch' in df.columns:
        count_by_branch = df['Branch'].value_counts().reset_index()
        count_by_branch.columns = ['Branch', 'Incident Count']
        fig = px.bar(count_by_branch, x='Branch', y='Incident Count', title="Incidents per Branch")
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("⚠️ Incident Breakdown by Type")
    if 'Incident Type' in df.columns:
        count_by_type = df['Incident Type'].value_counts().reset_index()
        count_by_type.columns = ['Incident Type', 'Count']
        fig2 = px.pie(count_by_type, names='Incident Type', values='Count', title="Incident Breakdown")
        st.plotly_chart(fig2, use_container_width=True)
