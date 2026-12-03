# main.py
# 두근두근 급식실 - 스트림릿 앱 (순위 + 흰 배경 노란 별 + 왕관/울음 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 흰 배경에 노란 별 무늬 만들기 (CSS)
# CSS는 웹페이지를 꾸미는 언어야.
# 노란 별(★) 글자를 그린 작은 그림을 타일처럼 반복해서 배경에 깔아 줘.
# (주소 안에서는 #을 %23으로 써야 해서 노란색 #FFC107을 %23FFC107로 적었어.)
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
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목 표시
st.title("⭐ 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴 하트 순위")

# 4. 메뉴 목록
# 딕셔너리는 "이름: 값" 짝으로 저장하는 방법이야.
# 여기서는 "메뉴 이름: 그림 주소" 짝으로 저장했어.
menus = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수 저장하기
# st.session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장 공간이야.
# 처음 실행할 때만 "hearts"가 없으므로, 모든 메뉴의 하트 수를 0으로 만들어 둔다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 6. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킨다.
    st.session_state["hearts"][menu_name] += 1


# 7. 하트 수가 많은 순서대로 메뉴 정렬하기
hearts = st.session_state["hearts"]
# sorted: 정렬 함수. 하트 수에 -를 붙여서 큰 수가 앞에 오게 해.
# 하트 수가 같으면 원래 메뉴 순서가 유지돼.
sorted_menus = sorted(menus.keys(), key=lambda m: -hearts[m])

# 가장 많은 하트 수와 가장 적은 하트 수 구하기
max_heart = max(hearts.values())
min_heart = min(hearts.values())

# 8. 순위대로 한 줄씩 보여 주기
rank = 0            # 현재 순위
prev_count = None   # 바로 앞 메뉴의 하트 수 (동점 확인용)

for index, menu in enumerate(sorted_menus):
    count = hearts[menu]

    # 앞 메뉴와 하트 수가 다를 때만 순위를 갱신 (같으면 공동 순위)
    if count != prev_count:
        rank = index + 1
    prev_count = count

    # 왕관/울음 표정 정하기
    # 모든 메뉴의 하트 수가 같으면(예: 처음 0개) 표시하지 않아.
    icon = ""
    if max_heart != min_heart:
        if count == max_heart:
            icon = "👑"   # 하트가 가장 많은 
