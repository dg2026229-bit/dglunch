# main.py
# 두근두근 급식실 - 스트림릿 앱 (순위 + 별 배경 + 왕관/울음 버전)
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 별이 반짝이는 밤하늘 배경 만들기 (CSS)
# CSS는 웹페이지를 꾸미는 언어야. 작은 하얀 점(별)을 여러 개 겹쳐서 타일처럼 반복해.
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
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목 표시
st.title("🌟 두근두근 급식실")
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
    # 해당 메뉴의 하트 수를 1 증가시킨다.
    st.session_state["hearts"][menu_name] += 1


# 7. 하트 수가 많은 순서대로 메뉴 정렬하기
hearts = st.session_state["hearts"]
# sorted: 정렬 함수. key로 기준을 정하고, 하트 수에 -를 붙여서 큰 수가 앞에 오게 해.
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

    # 앞 메뉴와 하트 수가 다를 때만 순위를 index+1로 갱신 (같으면 공동 순위)
    if count != prev_count:
        rank = index + 1
    prev_count = count

    # 왕관/울음 표정 정하기
    # 모든 메뉴의 하트 수가 같으면(예: 처음 0개) 표시하지 않아.
    icon = ""
    if max_heart != min_heart:
        if count == max_heart:
            icon = "👑"   # 하트가 가장 많은 메뉴
        elif count == min_heart:
            icon = "😭"   # 하트가 가장 적은 메뉴

    # 한 줄을 네 칸으로 나누기 (순위 / 그림 / 메뉴 이름 / 하트 버튼)
    col_rank, col_img, col_name, col_btn = st.columns(
        [0.8, 1, 2, 1.5], vertical_alignment="center"
    )

    with col_rank:
        st.markdown(f"### {rank}위")

    with col_img:
        st.image(menus[menu], use_container_width=True)

    with col_name:
        st.markdown(f"**{icon} {menu}**")

    with col_btn:
        st.button(
            f"❤️ {count}",
            key=f"btn_{menu}",
            on_click=add_heart,
            args=(menu,),
        )
