import streamlit as st

# Define quiz questions
questions = [
    {
        "question": "Who was the first President of India?",
        "options": ["Rajendra Prasad", "Jawaharlal Nehru", "Sarvepalli Radhakrishnan", "C. Rajagopalachari"],
        "answer": "Rajendra Prasad"
    },
    {
        "question": "In which year did India gain independence?",
        "options": ["1942", "1947", "1950", "1935"],
        "answer": "1947"
    },
    {
        "question": "Who was known as the Iron Man of India?",
        "options": ["Subhas Chandra Bose", "Sardar Vallabhbhai Patel", "Bhagat Singh", "Bal Gangadhar Tilak"],
        "answer": "Sardar Vallabhbhai Patel"
    },
    {
        "question": "Which Mughal emperor built the Taj Mahal?",
        "options": ["Akbar", "Aurangzeb", "Shah Jahan", "Babur"],
        "answer": "Shah Jahan"
    },
    {
        "question": "Who was the founder of the Maurya Empire?",
        "options": ["Ashoka", "Bindusara", "Chandragupta Maurya", "Bimbisara"],
        "answer": "Chandragupta Maurya"
    },
    {
        "question": "Which movement did Mahatma Gandhi start in 1942?",
        "options": ["Non-Cooperation Movement", "Civil Disobedience Movement", "Quit India Movement", "Swadeshi Movement"],
        "answer": "Quit India Movement"
    },
    {
        "question": "Who was the last Governor-General of independent India?",
        "options": ["Lord Mountbatten", "C. Rajagopalachari", "Warren Hastings", "Lord Curzon"],
        "answer": "C. Rajagopalachari"
    },
    {
        "question": "Which battle marked the beginning of British rule in India?",
        "options": ["Battle of Plassey", "Battle of Panipat", "Battle of Buxar", "Battle of Haldighati"],
        "answer": "Battle of Plassey"
    },
    {
        "question": "Who was the first woman Prime Minister of India?",
        "options": ["Indira Gandhi", "Sarojini Naidu", "Pratibha Patil", "Vijaya Lakshmi Pandit"],
        "answer": "Indira Gandhi"
    },
    {
        "question": "Which Indian king is known for spreading Buddhism outside India?",
        "options": ["Ashoka", "Chandragupta Maurya", "Harsha", "Kanishka"],
        "answer": "Ashoka"
    }
]

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = 0
if "score" not in st.session_state:
    st.session_state.score = 0
if "answers" not in st.session_state:
    st.session_state.answers = {}
if "username" not in st.session_state:
    st.session_state.username = ""

# Page 0: Get user name
if st.session_state.page == 0:
    st.title("Indian History Quiz")
    st.session_state.username = st.text_input("Enter your name:")
    if st.session_state.username:
        if st.button("Start Quiz", key="start_quiz"):
            st.session_state.page = 1

# Pages 1–10: Questions
elif 1 <= st.session_state.page <= len(questions):
    q_index = st.session_state.page - 1
    question = questions[q_index]
    st.header(f"Question {st.session_state.page} of {len(questions)}")
    st.write(question["question"])
    choice = st.radio("Select your answer:", question["options"], key=f"q{q_index}")

    # Flag logic to avoid double-click issue
    flag_key = f"next_pressed_{q_index}"
    if flag_key not in st.session_state:
        st.session_state[flag_key] = False

    if st.button("Next", key=f"next_button_{q_index}"):
        st.session_state[flag_key] = True

    if st.session_state[flag_key]:
        st.session_state.answers[q_index] = choice
        if choice == question["answer"]:
            st.session_state.score += 1
        st.session_state.page += 1
        st.session_state[flag_key] = False  # reset flag

# Final Page: Results
else:
    st.title("Quiz Results")
    st.write(f"Name: {st.session_state.username}")
    st.write(f"Your Score: {st.session_state.score} / {len(questions)}")

    st.subheader("Review Answers")
    for i, q in enumerate(questions):
        st.write(f"Q{i+1}: {q['question']}")
        st.write(f"Your Answer: {st.session_state.answers.get(i, 'Not answered')}")
        st.write(f"Correct Answer: {q['answer']}")
        st.write("---")

    st.success("🎉 Thank you for participating in the Indian History Quiz!")

    # Retry and Exit buttons
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Retry Quiz", key="retry"):
            st.session_state.page = 0
            st.session_state.score = 0
            st.session_state.answers = {}
    with col2:
        if st.button("Exit", key="exit"):
            st.stop()
