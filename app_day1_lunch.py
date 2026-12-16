from pathlib import Path
import random

import streamlit as st

st.set_page_config(page_title="중앙고 오늘의 점심 & 행운 룰렛", page_icon="🍱")
intro, portrait = st.columns([3, 1], vertical_alignment="center")
with intro:
    st.title("중앙고 오늘의 점심 & 행운 룰렛")
with portrait:
    st.image(
        Path(__file__).parent / "assets" / "lunch_photo.webp",
        caption="오늘의 추천을 함께할 마녀 친구",
        alt="검은색과 보라색 마녀 의상을 입은 은발 캐릭터.",
        width=220,
    )

mood = st.radio("오늘 기분을 선택하세요", ["피곤함", "보통", "최고"], horizontal=True)

if st.button("오늘의 추천 뽑기!", type="primary", width="stretch"):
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