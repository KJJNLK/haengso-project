from graphics import *
import time

# [1. 데이터 설정] - 퀴즈 문제 텍스트에도 줄바꿈(\n)을 넣어 칸을 절대 벗어나지 않게 수정!
quiz_items = [
    {
        "guide": "행소박물관은 지하 1층, 지상 1층,\n지상 2층으로 총 3개의 층이 있어!", 
        "question": "행소박물관은 지하와 지상을 합쳐\n총 몇 개의 층으로 이루어져 있나요?", 
        "answer": "3개"
    },
    {
        "guide": "지상 2층에는 총 2개의 전시실이\n마련되어 있지.", 
        "question": "지상 2층에 있는 전시실은 총 몇 개인가요?", 
        "answer": "2개"
    },
    {
        "guide": "2층의 제1전시실은 '선사와 원사 문화 전시실'이고,\n제2전시실은 '가야실과 도자실'이야.", 
        "question": "2층 제2전시실에 있는 두 곳은\n가야실과 어느 실인가요?", 
        "answer": "도자실"
    },
    {
        "guide": "지상 1층에는 박물관의 이름을 딴\n'행소기념실'이 존재하고 있어.", 
        "question": "지상 1층에 존재하는\n기념실의 이름은 무엇인가요?", 
        "answer": "행소기념실"
    },
    {
        "guide": "또한 1층에는 '동곡실'이 있는데,\n이곳은 특별전시회가 열려서\n'특별전시실'이라고도 불러.", 
        "question": "1층에 위치하며 특별전시회가 열리는\n이곳의 이름은 무엇인가요?", 
        "answer": "동곡실"
    },
    {
        "guide": "이 동곡실에서는 정기적으로 행소박물관이\n소장 중인 아름다운 '민화'를 전시하기도 하지.", 
        "question": "동곡실에서 정기적으로 전시하는\n박물관 소장 유물은 무엇인가요?", 
        "answer": "민화"
    },
    {
        "guide": "박물관은 일요일, 1월 1일, 그리고\n설날과 추석 당일에는 문을 닫는 휴관일이야.", 
        "question": "신정(1월 1일), 명절 당일 외에\n매주 정기적으로 휴관하는 요일은 언제인가요?", 
        "answer": "일요일"
    },
    {
        "guide": "지하 1층에는 관람객들이 쉴 수 있는\n'카페'와 '시청각실'이 마련되어 있어.", 
        "question": "카페와 시청각실이 위치한 층은 어디인가요?\n(예: 지하1층, 지상1층)", 
        "answer": "지하1층"
    },
    {
        "guide": "박물관의 관람 시간은 월요일부터 토요일,\n오전 10시부터 17시까지 운영해!", 
        "question": "행소박물관의 관람은\n오후 몇 시까지 가능한가요? (예: n시)", 
        "answer": "17시"
    }
]

# [2. 보조 함수] - 후투티 그리기, 타이핑 효과, 버튼 디자인
def draw_hoopoe(win, x, y):
    """후투티 캐릭터를 그리는 함수"""
    crest = Polygon(Point(x-10, y-25), Point(x+5, y-45), Point(x+15, y-25))
    crest.setFill("#FFB703"); crest.setOutline("#E67E22"); crest.draw(win)
    body = Circle(Point(x, y), 30)
    body.setFill("#FFB703"); body.setOutline("#E67E22"); body.setWidth(2); body.draw(win)
    eye = Circle(Point(x+12, y-5), 4)
    eye.setFill("black"); eye.draw(win)
    beak = Polygon(Point(x+28, y), Point(x+55, y+5), Point(x+28, y+10))
    beak.setFill("#34495E"); beak.draw(win)
    return [crest, body, eye, beak]

def typing_effect(text_obj, target_text, delay=0.03):
    """한 글자씩 써지는 연출"""
    temp_text = ""
    for char in target_text:
        temp_text += char
        text_obj.setText(temp_text)
        time.sleep(delay)

def draw_styled_button(win, p1, p2, color, text, text_color="white"):
    """그림자 효과가 있는 입체 버튼"""
    shadow = Rectangle(Point(p1.getX()+3, p1.getY()+3), Point(p2.getX()+3, p2.getY()+3))
    shadow.setFill("#BDC3C7"); shadow.setOutline("#BDC3C7"); shadow.draw(win)
    btn = Rectangle(p1, p2)
    btn.setFill(color); btn.setOutline("white"); btn.setWidth(2); btn.draw(win)
    label = Text(Point((p1.getX()+p2.getX())/2, (p1.getY()+p2.getY())/2), text)
    label.setTextColor(text_color); label.setStyle("bold"); label.draw(win)
    return btn

# [3. 장면 함수] - 설명 모드
def run_learning(win):
    for item in win.items[:]: item.undraw()
    win.setBackground("#FDFEFE")
    draw_hoopoe(win, 100, 380) 
    
    speech_box = Rectangle(Point(150, 150), Point(560, 350))
    speech_box.setFill("white"); speech_box.setOutline("#AED6F1"); speech_box.setWidth(3); speech_box.draw(win)
    
    msg = Text(Point(345, 240), "")
    msg.setSize(12); msg.draw(win) 

    # 자기소개
    intro = "안녕? 난 우리 학교의 교조 후투티야!\n지금부터 퀴즈를 풀기 전에 내가\n행소박물관에 대해 친절히 설명해줄게.\n\n[Enter를 눌러줘!]"
    typing_effect(msg, intro)
    while win.getKey() != "Return": pass

    # 지식 전달
    for data in quiz_items:
        msg.setText("")
        guide_text = f"🐥 후투티가 알려줄게!\n\n\"{data['guide']}\"\n\n(다음 내용은 Enter!)"
        typing_effect(msg, guide_text, delay=0.02)
        while win.getKey() != "Return": pass

    msg.setText(""); typing_effect(msg, "이제 박물관에 대해 잘 알겠지?\n자, 그럼 네 실력을 검증하러 가볼까!\n\n[Enter를 눌러줘!]")
    while win.getKey() != "Return": pass

# [4. 장면 함수] - 퀴즈 모드
def run_quiz(win):
    for item in win.items[:]: item.undraw()
    win.setBackground("#FCF3CF")

    header = Rectangle(Point(0, 0), Point(600, 60))
    header.setFill("#2C3E50"); header.draw(win)
    h_text = Text(Point(300, 30), "🏆 행소박물관 마스터 퀴즈")
    h_text.setTextColor("white"); h_text.setSize(16); h_text.setStyle("bold"); h_text.draw(win)

    # 💡 퀴즈 카드의 크기를 아래로 살짝 더 넓혀서(210 -> 220) 줄바꿈된 문장이 여유롭게 들어가도록 조정
    question_card = Rectangle(Point(50, 95), Point(550, 220)) 
    question_card.setFill("white"); question_card.setOutline("#F39C12"); question_card.setWidth(2); question_card.draw(win)

    # 💡 텍스트 배치 중심을 살짝 내렸습니다 (155 -> 158)
    question_text = Text(Point(300, 158), ""); question_text.setSize(12); question_text.draw(win)
    input_box = Entry(Point(300, 270), 15); input_box.setFill("white"); input_box.draw(win)
    feedback = Text(Point(300, 380), ""); feedback.draw(win)
    draw_hoopoe(win, 80, 420)

    score = 0
    for i, data in enumerate(quiz_items):
        win.setBackground("#FCF3CF")
        
        # 💡 문제 질문과 (띄어쓰기 없이...) 안내 멘트 사이의 간격을 정교하게 배치
        question_text.setText(f"Q{i+1}. {data['question']}\n\n(띄어쓰기 없이 정확히 입력해줘!)")
        input_box.setText(""); feedback.setText("정답 입력 후 [Enter]!"); feedback.setTextColor("black")
        
        while win.getKey() != "Return": pass
        user_ans = input_box.getText().strip()
        
        if user_ans == data['answer']:
            score += 1
            win.setBackground("#D5F5E3")
            feedback.setText("⭕ 정답이야! 대단한걸?"); feedback.setTextColor("#27AE60")
        else:
            win.setBackground("#FADBD8")
            feedback.setText(f"❌ 틀렸어! 정답은 '{data['answer']}'야."); feedback.setTextColor("#C0392B")
        
        feedback.setText(feedback.getText() + "\n\n(다음 문제는 Enter!)")
        while win.getKey() != "Return": pass

    # 최종 결과
    for item in win.items[:]: item.undraw()
    win.setBackground("#2C3E50")
    
    if score == len(quiz_items):
        rank = "🥇 행소박물관 명예 관장"
    elif score >= len(quiz_items) // 2:
        rank = "🥈 유물 탐험가"
    else:
        rank = "🥉 박물관 새내기"
        
    res_text = f"모든 과정을 마쳤어!\n\n최종 점수: {score} / {len(quiz_items)}\n나의 등급: {rank}\n\n수고했어!"
    res = Text(Point(300, 230), res_text)
    res.setTextColor("#F1C40F"); res.setSize(18); res.setStyle("bold"); res.draw(win)
    
    exit_msg = Text(Point(300, 420), "(아무 키나 누르면 프로그램이 종료됩니다)")
    exit_msg.setTextColor("white"); exit_msg.draw(win)
    win.getKey()

# [5. 메인 실행부]
def main():
    win = GraphWin("행소박물관 스마트 가이드", 600, 500)
    win.setBackground("#EBEDEF")

    title = Text(Point(300, 100), "행소박물관에 대해 알아보자")
    title.setSize(28); title.setStyle("bold"); title.setTextColor("#2C3E50"); title.draw(win)

    draw_styled_button(win, Point(60, 220), Point(280, 380), "#3498DB", "🐥\n후투티 가이드\n(설명 듣고 퀴즈)")
    draw_styled_button(win, Point(320, 220), Point(540, 380), "#2ECC71", "📝\n퀴즈 챌린지\n(바로 시작)", "black")

    while True:
        pt = win.getMouse()
        if 60 <= pt.getX() <= 280 and 220 <= pt.getY() <= 380:
            run_learning(win)
            run_quiz(win)
            break
        elif 320 <= pt.getX() <= 540 and 220 <= pt.getY() <= 380:
            run_quiz(win)
            break
    win.close()

if __name__ == "__main__":
    main()