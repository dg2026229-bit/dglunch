# main.py
# 두근두근 급식실 - 스트림릿 앱 (흰 배경 + 노란 별, 사진/이름 확실히 보이는 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 꾸미기 (CSS)
# 흰 배경 + 노란 별 무늬, 그리고 메뉴 카드(사진 + 이름) 모양
st.markdown(
    """
    <style>
    .stApp {
        background-color: #ffffff;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Ctext x='20' y='40' font-size='22' fill='%23FFC107'%3E★%3C/text%3E%3Ctext x='120' y='90' font-size='16' fill='%23FFC107'%3E★%3C/text%3E%3Ctext x='60' y='150' font-size='18' fill='%23FFC107'%3E★%3C/text%3E%3Ctext x='160' y='180' font-size='22' fill='%23FFC107'%3E★%3C/text%3E%3C/svg%3E");
        background-size: 200px 200px;
    }
    [data-testid="stHeader"] {
        background: transparent;
    }
    /* 모든 글자를 어두운 색으로 강제 (흰 배경에서 안 보이는 문제 방지) */
    .stApp h1, .stApp h2, .stApp h3,
    .stApp [data-testid="stMarkdownContainer"],
    .stApp [data-testid="stMarkdownContainer"] * {
        color: #222222 !important;
    }
    /* 버튼: 연한 노란 배경 + 어두운 글자 */
    .stApp button, .stApp button * {
        color: #222222 !important;
        background-color: #fff8e1;
    }

    /* 사진 + 이름 카드 */
    .menu-card {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 6px 10px;
        background-color: #ffffff;
        border: 2px solid #FFC107;
        border-radius: 14px;
        font-size: 18px;
        font-weight: bold;
    }
    .menu-card img {
        width: 80px;
        height: 80px;
        object-fit: cover;
        border-radius: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목 표시
st.title("⭐ 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴 하트 순위")

# 4. 메뉴 목록 (메뉴 이름: 그림 주소)
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64f
