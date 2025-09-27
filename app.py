import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="Google AI 최종 연결 테스트", page_icon="🧪")

st.title("🧪 Google AI 최종 연결 테스트")

st.info(
    "이 앱은 당신의 Streamlit 환경과 Google AI API가 "
    "정상적으로 연결되는지 확인하기 위한 최종 진단 도구입니다."
)

st.markdown("---")

# 1단계: API 키 불러오기 테스트
try:
    genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
    st.success("✅ 1단계 성공: Streamlit 비밀금고에서 API 키를 성공적으로 불러왔습니다.")
except Exception as e:
    st.error("❌ 1단계 실패: Streamlit 비밀금고(Secrets)에서 API 키를 찾을 수 없습니다.")
    st.write("Streamlit 설정에서 API 키가 정확히 저장되었는지 다시 한번 확인해주세요.")
    st.stop()

# 2단계: AI 모델 불러오기 테스트
try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    st.success("✅ 2단계 성공: Google AI 모델('gemini-1.5-flash')을 성공적으로 불러왔습니다.")
except Exception as e:
    st.error("❌ 2단계 실패: AI 모델을 불러오는 데 실패했습니다. 이것은 보통 API 키의 권한 문제입니다.")
    st.exception(e)
    st.stop()

st.markdown("---")

# 3단계: 실제 통신 테스트
st.subheader("📤 3단계: 실제 통신 테스트")
if st.button("Google AI에게 인사 요청하기"):
    with st.spinner("Google AI에 연결하여 응답을 기다리는 중..."):
        try:
            # 가장 간단한 요청을 보냅니다.
            response = model.generate_content("AI, '연결 성공!' 이라고 간단하게 대답해줘.")
            
            st.balloons()
            st.success("🎉 최종 성공! 🎉")
            st.markdown("---")
            st.subheader("AI의 응답:")
            st.write(response.text)
            st.info("축하합니다! 이제 당신의 계정과 API 키는 완벽하게 작동합니다. 이전 앱의 문제도 해결될 것입니다.")

        except Exception as e:
            st.error("😭 최종 실패! 😭")
            st.markdown("---")
            st.subheader("발생한 오류:")
            st.exception(e)
            st.warning(
                "이것은 당신의 구글 클라우드 계정 또는 프로젝트 자체에 근본적인 권한 문제가 있다는 "
                "결정적인 증거입니다. 이 경우, 구글 클라우드 고객센터에 직접 문의하는 것이 유일한 해결책일 수 있습니다."
            )

