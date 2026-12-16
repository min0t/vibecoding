import random

import streamlit as st

st.set_page_config(page_title="중앙고 오늘의 점심 & 행운 룰렛", page_icon="🍱")
st.title("중앙고 오늘의 점심 & 행운 룰렛")
mood = st.radio("오늘 기분을 선택하세요", ["피곤함", "보통", "최고"], horizontal=True)

if st.button("오늘의 추천 뽑기!", type="primary", use_container_width=True):
    menu = random.choice(["김치볶음밥", "돈가스", "비빔밥", "불고기", "파스타"])
    cheer = random.choice(["오늘도 충분히 잘하고 있어요!", "작은 한 걸음이 큰 변화를 만들어요!", "맛있는 점심 먹고 힘내세요!"])
    color = random.choice(["빨강", "파랑", "노랑", "초록", "보라"])

    st.subheader("오늘의 추천 결과")
    st.caption(f"오늘 기분: {mood}")
    cards = st.columns(3)
    for column, heading, value in zip(cards, ["오늘의 메뉴 🍽️", "응원 한마디 💬", "행운의 색깔 🎨"], [menu, cheer, color]):
        with column:
            with st.container(border=True):
                st.markdown(f"#### {heading}")
                st.markdown(f"### {value}")
    st.balloons()