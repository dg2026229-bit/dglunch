# main.py
# 두근두근 급식실 - 스트림릿 앱 (흰 배경 + 노란 별 + 1등 핑크 테두리)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 꾸미기 (CSS)
# - 배경: 흰색 + 노란 별(★) 무늬
# - 1등 줄: 안에 'top-marker'라는 표시가 있으면 핑크 테두리 + 빛나는 효과
#   (:has() 는 "안에 ~가 들어 있는 상자"를 찾는 CSS 문법이야.)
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
    .stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp span {
        color: #222222;
    }
    .stApp button, .stApp button * {
        color: #222222 !important;
        background-color: #fff8e1;
    }
    .stApp button {
        border: 1px solid #FFC107;
    }

    /* 빛나는 효과: 그림자가 커졌다 작아졌다 반복 */
    @keyframes pink-glow {
        0%, 100% { box-shadow: 0 0 6px #ff69b4, 0 0 12px #ff69b4; }
        50%      { box-shadow: 0 0 16px #ff1493, 0 0 32px #ff69b4; }
    }
    /* top-marker가 들어 있는 줄(=1등 줄)만 핑크 테두리 */
    div[data-testid="stHorizontalBlock"]:has(.top-marker) {
        border: 3px solid #ff69b4;
        border-radius: 16px;
        padding: 8px;
        background-color: #fff0f6;
        animation: pink-glow 1.5s ease-in-out infinite;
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
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수 저장하기 (처음 한 번만 0으로 만들기)
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 6. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    st.session_state["hearts"][menu_name] += 1


# 7. 하트 수가 많은 순서대로 메뉴 정렬하기
hearts = st.session_state["hearts"]
sorted_menus = sorted(menus.keys(), key=lambda m: -hearts[m])

max_heart = max(hearts.values())
min_heart = min(hearts.values())

# 8. 순위대로 한 줄씩 보여 주기
rank = 0
prev_count = None

for index, menu in enumerate(sorted_menus):
    count = hearts[menu]

    # 앞 메뉴와 하트 수가 다를 때만 순위 갱신 (같으면 공동 순위)
    if count != prev_count:
        rank = index + 1
    prev_count = count

    # 모두 같은 하트 수(처음 0개)이면 1등/꼴등 표시 없음
    is_top = (max_heart != min_heart) and (count == max_heart)

    icon = ""
    if max_heart != min_heart:
        if count == max_heart:
            icon = "👑"
        elif count == min_heart:
            icon = "😭"

    # 한 줄을 네 칸으로 나누기 (순위 / 그림 / 메뉴 이름 / 하트 버튼)
    col_rank, col_img, col_name, col_btn = st.columns([1, 1.2, 2, 1.5])

    with col_rank:
        # 
