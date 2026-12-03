# main.py
# 두근두근 급식실 - 스트림릿 앱
# 실행 방법(내 컴퓨터): streamlit run main.py

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="❤️")

# 2. 앱 제목 표시
st.title("두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴")

# 3. 메뉴 목록 (리스트에 문자열로 저장)
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치",
]

# 4. 하트 수 저장하기
# st.session_state는 버튼을 눌러 화면이 새로고침되어도 값을 기억해 주는 저장 공간이야.
# 처음 실행할 때만 "hearts"가 없으므로, 모든 메뉴의 하트 수를 0으로 만들어 둔다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menus}


# 5. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킨다.
    st.session_state["hearts"][menu_name] += 1


# 6. 메뉴를 한 줄씩 보여 주기
for menu in menus:
    # 한 줄을 두 칸으로 나눈다. (왼쪽: 메뉴 이름, 오른쪽: 하트 버튼)
    col1, col2 = st.columns([3, 2])

    # 왼쪽 칸: 메뉴 이름을 글자로 보여 주기
    with col1:
        st.write(f"🍽️ {menu}")

    # 오른쪽 칸: 하트 버튼 (버튼 글자에 현재 하트 수 표시)
    with col2:
        count = st.session_state["hearts"][menu]
        st.button(
            f"❤️ {count}",
            key=f"btn_{menu}",        # 버튼마다 서로 다른 이름표(key)가 필요해
            on_click=add_heart,       # 클릭하면 add_heart 함수 실행
            args=(menu,),             # 함수에 넘겨줄 값(메뉴 이름)
        )
