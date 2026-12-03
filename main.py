# main.py
# 두근두근 급식실 - 스트림릿 앱 (순위 + 별 배경 + 왕관/울음 + 사진 클릭 시 재료 보기)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 꾸미기 (CSS)
# CSS는 웹페이지를 꾸미는 언어야. 별이 있는 밤하늘 배경과 재료 상자를 꾸며 줘.
st.markdown(
    """
    <style>
    /* 앱 전체 배경: 어두운 하늘색 + 별 점들 */
    .stApp {
        background-color: #0b1033;
        background-image:
            radial-gradient(2px 2px at 20px 30px, #ffffff, transparent),
            radial-gradient(2px 2px at 60px 120px, #ffe9a8, transparent),
            radial-gradient(1.5px 1.5px at 110px 60px, #ffffff, transparent),
            radial-gradient(2px 2px at 150px 160px, #ffffff, transparent),
            radial-gradient(1.5px 1.5px at 180px 20px, #ffe9a8, transparent),
            radial-gradient(1px 1px at 90px 180px, #ffffff, transparent);
        background-size: 200px 200px;
    }
    /* 윗부분 헤더를 투명하게 */
    [data-testid="stHeader"] {
        background: transparent;
    }
    /* 글자를 밝은 색으로 (어두운 배경에서 잘 보이도록) */
    .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span, .stApp div {
        color: #ffffff;
    }
    /* 버튼은 밝은 배경 + 어두운 글자로 */
    .stApp button, .stApp button * {
        color: #222222 !important;
        background-color: #fff5f7;
    }

    /* 사진 + 이름 부분(눌러서 재료를 펼치는 곳) */
    details.menu-info summary {
        cursor: pointer;            /* 마우스를 올리면 손가락 모양 */
        display: flex;
        align-items: center;        /* 사진과 이름을 세로 가운데 정렬 */
        gap: 12px;
        list-style: none;           /* 기본 화살표 숨기기 */
    }
    details.menu-info summary::-webkit-details-marker {
        display: none;
    }
    details.menu-info img {
        width: 90px;
        border-radius: 10px;
    }
    /* 펼쳐지는 재료 상자 */
    details.menu-info .ingredients {
        margin-top: 8px;
        padding: 8px 12px;
        border-radius: 10px;
        background-color: rgba(255, 255, 255, 0.15);
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목 표시
st.title("🌟 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴 하트 순위")
st.caption("👆 음식 사진을 누르면 재료를 볼 수 있어요!")

# 4. 메뉴 목록 (메뉴 이름: 그림 주소)
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 4-2. 메뉴별 재료 (메뉴 이름: 재료 글자)
# 일반적인 조리법을 바탕으로 적은 예시야. 실제 급식 재료와 다를 수 있어.
ingredients = {
    "친환경잡곡밥": "쌀, 보리, 현미, 찹쌀, 검정콩",
    "꿀호떡": "밀가루, 꿀, 설탕, 견과류, 효모",
    "설렁탕": "소뼈, 소고기, 대파, 소금, 마늘",
    "고등어무조림": "고등어, 무, 대파, 고춧가루, 간장, 마늘",
    "시금치나물": "시금치, 참기름, 마늘, 소금, 깨",
    "미트볼데리야끼볶음": "미트볼(돼지고기·소고기), 데리야끼소
