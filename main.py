# main.py
# 두근두근 급식실 - 스트림릿 앱 (흰 배경 + 노란 별 + 1등 핑크 테두리 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 꾸미기 (CSS)
# CSS는 웹페이지를 꾸미는 언어야.
# - 배경: 흰색 + 노란 별(★) 무늬를 타일처럼 반복
# - 1등 줄: 핑크색 테두리 + 깜빡이며 빛나는 효과
#   (주소 안에서 #은 %23으로 써야 해서 노란색 #FFC107을 %23FFC107로 적었어.)
st.markdown(
    """
    <style>
    /* 앱 전체 배경: 흰색 + 노란 별 무늬 */
    .stApp {
        background-color: #ffffff;
        background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='200' height='200'%3E%3Ctext x='20' y='40' font-size='22' fill='%23FFC107'%3E★%3C/text%3E%3Ctext x='120' y='90' font-size='16' fill='%23FFC107'%3E★%3C/text%3E%3Ctext x='60' y='150' font-size='18' fill='%23FFC107'%3E★%3C/text%3E%3Ctext x='160' y='180' font-size='22' fill='%23FFC107'%3E★%3C/text%3E%3C/svg%3E");
        background-size: 200px 200px;
    }
    /* 윗부분 헤더를 투명하게 */
    [data-testid="stHeader"] {
        background: transparent;
    }
    /* 흰 배경이므로 글자는 어두운 색으로 */
    .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span, .stApp div {
        color: #222222;
    }
    /* 버튼: 연한 노란 배경 + 어두운 글자 + 테두리 */
    .stApp button, .stApp button * {
        color: #222222 !important;
        background-color: #fff8e1;
    }
    .stApp button {
        border: 1px solid #FFC107;
    }

    /* 빛나는 효과 정의: 그림자가 커졌다 작아졌다 반복 */
    @keyframes pink-glow {
        0%, 100% { box-shadow: 0 0 6px #ff69b4, 0 0 12px #ff69b4; }
        50%      { box-shadow: 0 0 16px #ff1493, 0 0 32px #ff69b4; }
    }
    /* 이름이 top_ 으로 시작하는 줄(=1등 줄)만 핑크 테두리 + 빛나게 */
    [class*="st-key-top_"] {
        border: 3px solid #ff69b4;
        border-radius: 16px;
        padding: 8px;
        background-color: #fff0f6;
        animation: pink-glow 1.5s 
