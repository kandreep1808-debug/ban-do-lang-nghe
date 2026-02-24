import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
import streamlit.components.v1 as components # <--- Thêm thư viện này để nhúng Iframe

# Mở rộng giao diện trang web tràn màn hình
st.set_page_config(layout="wide")
st.title("🗺️ Bản đồ Làng nghề Hà Nội & Thổ địa AI")

# Chia màn hình làm 2 cột: Cột 1 (Bản đồ) chiếm 2 phần, Cột 2 (Chatbot) chiếm 1 phần
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📍 Khám phá không gian")
    # Dữ liệu bản đồ
    data = pd.DataFrame({
        'Ten': ['Làng Gốm Bát Tràng', 'Làng Nón Chuông'],
        'Lat': [20.9768, 20.8405],
        'Lon': [105.9145, 105.7877],
        'MoTa': ['Nơi lưu giữ tinh hoa gốm sứ hàng trăm năm.', 'Làng nghề làm nón lá truyền thống nức tiếng.']
    })

    # Vẽ bản đồ
    m = folium.Map(location=[21.0285, 105.8542], zoom_start=10)
    for i, row in data.iterrows():
        folium.Marker(
            location=[row['Lat'], row['Lon']],
            popup=f"<b>{row['Ten']}</b><br>{row['MoTa']}",
            icon=folium.Icon(color="darkred", icon="info-sign")
        ).add_to(m)
    
    # Hiển thị bản đồ
    st_folium(m, width=700, height=500)

with col2:
    st.subheader("🤖 Thổ địa AI")
    
    # Nhúng trực tiếp "bộ não" của Chatbase vào đây:
    components.html(
        """
        <iframe
            src="https://www.chatbase.co/chatbot-iframe/SfjJAP7Fn4qLwzo6baoFC"
            width="100%"
            style="height: 100%; min-height: 600px"
            frameborder="0"
        ></iframe>
        """,
        height=650, # Chỉnh chiều cao khung chat cho cân đối với bản đồ
    )