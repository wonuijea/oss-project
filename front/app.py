import streamlit as st
import requests
import os

# FastAPI 백엔드 주소 (환경변수로 주입, 기본값은 localhost)
BACKEND_URL = os.environ.get("BACKEND_URL", "http://localhost:8000")

# 페이지 설정
st.set_page_config(
    page_title="✈️ 여행지 추천기",
    page_icon="✈️",
    layout="centered",
)

# 헤더
st.title("✈️ 나만의 여행지 추천기")
st.markdown("조건을 입력하면 딱 맞는 여행지 3곳을 추천해드립니다!")
st.divider()

# 입력 폼
col1, col2 = st.columns(2)

with col1:
    budget = st.selectbox(
        "💰 예산",
        options=["저예산", "중간", "넉넉"],
        help="전체 여행 예산 수준을 선택하세요"
    )

    activity = st.selectbox(
        "🎯 선호 활동",
        options=["자연/휴양", "도시/문화", "음식/쇼핑", "액티비티"],
        help="여행에서 주로 즐기고 싶은 활동"
    )

with col2:
    duration = st.selectbox(
        "📅 여행 기간",
        options=["1~3일", "4~7일", "1주 이상"],
        help="예상 여행 일정"
    )

    companion = st.selectbox(
        "👥 동행 유형",
        options=["혼자", "커플", "가족", "친구"],
        help="누구와 함께 떠나시나요?"
    )

st.divider()

# 추천 버튼
if st.button("🔍 여행지 추천받기", use_container_width=True, type="primary"):
    with st.spinner("여행지를 탐색 중입니다..."):
        try:
            response = requests.post(
                f"{BACKEND_URL}/recommend",
                json={
                    "budget": budget,
                    "duration": duration,
                    "activity": activity,
                    "companion": companion,
                },
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()

            st.success(f"조건에 맞는 여행지 {data['total_matched']}곳 중 {len(data['recommendations'])}곳을 추천해드립니다!")
            st.divider()

            # 추천 결과 카드 표시
            st.subheader("🌍 추천 여행지")
            for i, dest in enumerate(data["recommendations"], 1):
                with st.container(border=True):
                    st.markdown(f"### {dest['emoji']} {i}위. {dest['name']}")
                    st.write(dest["description"])

            st.divider()
            # 입력 조건 요약
            with st.expander("📋 입력 조건 확인"):
                inp = data["input"]
                st.write(f"- 예산: {inp['budget']}")
                st.write(f"- 기간: {inp['duration']}")
                st.write(f"- 활동: {inp['activity']}")
                st.write(f"- 동행: {inp['companion']}")

        except requests.exceptions.ConnectionError:
            st.error(f"❌ 백엔드 서버에 연결할 수 없습니다. ({BACKEND_URL})")
        except requests.exceptions.Timeout:
            st.error("❌ 요청 시간이 초과되었습니다. 잠시 후 다시 시도해주세요.")
        except Exception as e:
            st.error(f"❌ 오류가 발생했습니다: {e}")

# 하단 안내
st.divider()
st.caption("💡 같은 조건으로 다시 눌러보면 다른 여행지가 추천됩니다!")
