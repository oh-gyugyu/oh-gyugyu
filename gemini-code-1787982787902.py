import streamlit as st
import re

# ------------------------------------------------------------------------------
# 1. 채점 로직 함수 정의
# ------------------------------------------------------------------------------

def grade_set1_q1(ans1, ans2, ans3):
    score = 0
    feedback = []
    
    # (1) 번 검사
    keywords_1 = ["쉬운", "친숙한", "노력"]
    if any(kw in ans1 for kw in keywords_1):
        score += 1
        feedback.append("(1) 정답: 과제의 난이도(쉬운/친숙한)를 올바르게 제시했습니다.")
    else:
        feedback.append("(1) 오답: '쉬운 과제' 또는 '친숙한 과목' 등 난이도가 낮음을 나타내는 표현이 필요합니다.")
        
    # (2) 번 검사
    keywords_2 = ["혼자", "집중", "차분"]
    if any(kw in ans2 for kw in keywords_2):
        score += 1
        feedback.append("(2) 정답: 학습 방법(혼자 집중함)을 올바르게 제시했습니다.")
    else:
        feedback.append("(2) 오답: '혼자서 차분히 집중한다'는 의미가 포함되어야 합니다.")
        
    # (3) 번 검사 - 정확한 명칭
    if ans3.strip().replace(" ", "") == "사회적억제":
        score += 1
        feedback.append("(3) 정답: 학술 용어 '사회적 억제'를 정확히 작성했습니다.")
    else:
        feedback.append("(3) 오답: 정확한 용어인 '사회적 억제'만 정답으로 인정됩니다.")
        
    return score, feedback


def grade_set2_q1(ans1, ans2, ans3):
    score = 0
    feedback = []
    
    # (1) 번 검사
    if "고여" in ans1 and "물" in ans1:
        score += 1
        feedback.append("(1) 정답: 정전기의 비유적 표현(고여 있는 물)이 올바릅니다.")
    else:
        feedback.append("(1) 오답: '높은 곳에 고여 있는 물' 표현이 들어가야 합니다.")
        
    # (2) 번 검사
    keywords_2 = ["이동하지", "정지", "머물"]
    if any(kw in ans2 for kw in keywords_2):
        score += 1
        feedback.append("(2) 정답: 전하의 상태(이동하지 않음/정지 상태)를 정확히 기술했습니다.")
    else:
        feedback.append("(2) 오답: 전하가 '이동하지 않는다' 또는 '정지해 있다'는 표현이 필요합니다.")
        
    # (3) 번 검사
    keywords_3 = ["위험하지", "피해가 없", "안전"]
    if any(kw in ans3 for kw in keywords_3):
        score += 1
        feedback.append("(3) 정답: 위험성 유무(위험하지 않음)를 올바르게 판단했습니다.")
    else:
        feedback.append("(3) 오답: '위험하지 않다' 또는 '피해가 없다'는 결론이 제시되어야 합니다.")
        
    return score, feedback


def grade_set3_q1(ans1, ans2, ans3):
    score = 0
    feedback = []
    
    # (1) 번 검사
    if "로봇" in ans1 or "피겨" in ans1:
        score += 1
        feedback.append("(1) 정답: 올림픽 비유 대상(로봇의 피겨 스케이팅)을 올바르게 썼습니다.")
    else:
        feedback.append("(1) 오답: '로봇의 피겨 스케이팅'과 관련된 비유 대상이 포함되어야 합니다.")
        
    # (2) 번 검사 (근거 + 판단)
    has_reason = any(kw in ans2 for kw in ["감정", "철학", "이야기"])
    has_verdict = any(kw in ans2 for kw in ["아니다", "보기 어렵다", "없다"])
    if has_reason and has_verdict:
        score += 1
        feedback.append("(2) 정답: 인정 여부와 지문 속 근거(감정/철학 부재)를 모두 명시했습니다.")
    else:
        feedback.append("(2) 오답: '감정/철학이 없다'는 근거와 '예술로 보기 어렵다'는 결론이 함께 포함되어야 합니다.")
        
    # (3) 번 검사
    keywords_3 = ["변화", "범주", "확장", "넓"]
    if any(kw in ans3 for kw in keywords_3):
        score += 1
        feedback.append("(3) 정답: AI 예술의 가치(변화/범주 확장)를 정확히 작성했습니다.")
    else:
        feedback.append("(3) 오답: '미술계 변화' 또는 '예술의 범주 확장'이라는 가치가 명시되어야 합니다.")
        
    return score, feedback


def grade_expl_writing(sent1, sent2, req_methods):
    """서·논술형 2번 문장 서술 채점 함수 (공통)"""
    score = 0
    feedback = []
    
    def check_sentence(text, num_str):
        s_score = 0
        # 괄호 안 설명 방법 추출
        match = re.search(r'\((.*?)\)', text)
        if not match:
            return 0, f"({num_str}) 오답: 문장 끝 괄호 안에 사용한 설명 방법 명칭을 적어주세요. 예: (예시)"
            
        method_declared = match.group(1).strip()
        
        if method_declared not in req_methods:
            return 0, f"({num_str}) 오답: 작성하신 설명 방법 [{method_declared}]은(는) 허용 목록에 없습니다."
            
        # 문장 구조 검증 (간단 패턴 체크)
        if method_declared == "예시" and any(k in text for k in ["예를 들어", "도서관", "선수", "것처럼"]):
            s_score = 1
        elif method_declared == "대조" and any(k in text for k in ["반면", "달리", "아니라", "하지만"]):
            s_score = 1
        elif method_declared == "인과" and any(k in text for k in ["때문에", "하므로", "따라서", "결과"]):
            s_score = 1
        elif method_declared == "정의" and any(k in text for k in ["이란", "뜻한다", "말한다", " 의미"]):
            s_score = 1
        else:
            s_score = 0.5 # 명칭은 썼으나 문장 구조 매칭이 약할 때 부분 점수
            
        if s_score == 1:
            fb = f"({num_str}) 정답: [{method_declared}] 기법을 사용하여 논리적 문장을 작성했습니다."
        else:
            fb = f"({num_str}) 부분 점수: [{method_declared}] 표기는 작성했으나, 해당 설명 기법의 문장 특성이 명확하지 않습니다."
            
        return s_score, fb

    s1_score, fb1 = check_sentence(sent1, "1")
    s2_score, fb2 = check_sentence(sent2, "2")
    
    # 두 문장 간 설명 방법 중복 체크
    m1 = re.search(r'\((.*?)\)', sent1)
    m2 = re.search(r'\((.*?)\)', sent2)
    if m1 and m2 and m1.group(1).strip() == m2.group(1).strip():
        return s1_score, [fb1, fb2, "⚠️ 경고: (1)과 (2)에 서로 다른 설명 방법을 사용해야 합니다. (감점 요인)"]
        
    return s1_score + s2_score, [fb1, fb2]

# ------------------------------------------------------------------------------
# 2. Streamlit UI 화면 구성
# ------------------------------------------------------------------------------

st.set_page_config(page_title="서·논술형 자동 채점 시스템", layout="wide")
st.title("📝 서·논술형 답안 자동 채점 & 피드백 시스템")
st.caption("2회고사 대비 실전 모의고사 문항 1~3 세트 채점 프로그램")

set_choice = st.sidebar.selectbox("채점할 문항 세트를 선택하세요", ["세트 1: 사회적 촉진/억제", "세트 2: 정전기의 특징", "세트 3: AI와 예술"])

st.markdown("---")

if set_choice == "세트 1: 사회적 촉진/억제":
    st.header("🎯 [실전 적용 1] 사회적 촉진과 사회적 억제")
    
    st.subheader("[서·논술형 1] 요약표 채우기")
    c1, c2, c3 = st.columns(3)
    with c1:
        s1_a1 = st.text_input("(1) 과제의 특성/난이도", key="s1_1")
    with c2:
        s1_a2 = st.text_input("(2) 효율적인 환경 및 방법", key="s1_2")
    with c3:
        s1_a3 = st.text_input("(3) 관련된 심리 현상", key="s1_3")
        
    st.subheader("[서·논술형 2] 설명문 작성")
    s1_q2_1 = st.text_area("(1) 첫 번째 문장 작성 (끝에 설명 방법 괄호 표기)", key="s1_q2_1")
    s1_q2_2 = st.text_area("(2) 두 번째 문장 작성 (끝에 설명 방법 괄호 표기)", key="s1_q2_2")

    if st.button("세트 1 채점하기"):
        st.subheader("📊 채점 결과")
        
        # Q1 채점
        q1_score, q1_fb = grade_set1_q1(s1_a1, s1_a2, s1_a3)
        st.write(f"**[문항 1 점수]: {q1_score} / 3 점**")
        for fb in q1_fb:
            st.write(f"- {fb}")
            
        st.markdown("---")
        
        # Q2 채점
        q2_score, q2_fb = grade_expl_writing(s1_q2_1, s1_q2_2, ["예시", "대조", "인과", "정의"])
        st.write(f"**[문항 2 점수]: {q2_score} / 2 점**")
        for fb in q2_fb:
            st.write(f"- {fb}")

elif set_choice == "세트 2: 정전기의 특징":
    st.header("🎯 [실전 적용 2] 정전기의 특징")
    
    st.subheader("[서·논술형 1] 요약표 채우기")
    c1, c2, c3 = st.columns(3)
    with c1:
        s2_a1 = st.text_input("(1) 물의 상태에 비유", key="s2_1")
    with c2:
        s2_a2 = st.text_input("(2) 전하의 상태", key="s2_2")
    with c3:
        s2_a3 = st.text_input("(3) 위험성", key="s2_3")
        
    st.subheader("[서·논술형 2] 설명문 작성")
    s2_q2_1 = st.text_area("(1) 첫 번째 문장 작성 (끝에 설명 방법 괄호 표기)", key="s2_q2_1")
    s2_q2_2 = st.text_area("(2) 두 번째 문장 작성 (끝에 설명 방법 괄호 표기)", key="s2_q2_2")

    if st.button("세트 2 채점하기"):
        st.subheader("📊 채점 결과")
        
        q1_score, q1_fb = grade_set2_q1(s2_a1, s2_a2, s2_a3)
        st.write(f"**[문항 1 점수]: {q1_score} / 3 점**")
        for fb in q1_fb:
            st.write(f"- {fb}")
            
        st.markdown("---")
        
        q2_score, q2_fb = grade_expl_writing(s2_q2_1, s2_q2_2, ["비교", "대조", "인과", "정의", "예시"])
        st.write(f"**[문항 2 점수]: {q2_score} / 2 점**")
        for fb in q2_fb:
            st.write(f"- {fb}")

elif set_choice == "세트 3: AI와 예술":
    st.header("🎯 [실전 적용 3] 인공지능과 인간 예술")
    
    st.subheader("[서·논술형 1] 요약표 채우기")
    c1, c2, c3 = st.columns(3)
    with c1:
        s3_a1 = st.text_input("(1) 올림픽 경기에 비유", key="s3_1")
    with c2:
        s3_a2 = st.text_input("(2) 예술로 볼 수 있는가 (근거 포함)", key="s3_2")
    with c3:
        s3_a3 = st.text_input("(3) 예술로서의 가치", key="s3_3")
        
    st.subheader("[서·논술형 2] 설명문 작성")
    s3_q2_1 = st.text_area("(1) 첫 번째 문장 작성 (끝에 설명 방법 괄호 표기)", key="s3_q2_1")
    s3_q2_2 = st.text_area("(2) 두 번째 문장 작성 (끝에 설명 방법 괄호 표기)", key="s3_q2_2")

    if st.button("세트 3 채점하기"):
        st.subheader("📊 채점 결과")
        
        q1_score, q1_fb = grade_set3_q1(s3_a1, s3_a2, s3_a3)
        st.write(f"**[문항 1 점수]: {q1_score} / 3 점**")
        for fb in q1_fb:
            st.write(f"- {fb}")
            
        st.markdown("---")
        
        q2_score, q2_fb = grade_expl_writing(s3_q2_1, s3_q2_2, ["예시", "대조", "인과", "정의"])
        st.write(f"**[문항 2 점수]: {q2_score} / 2 점**")
        for fb in q2_fb:
            st.write(f"- {fb}")