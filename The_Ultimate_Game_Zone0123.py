import streamlit as st
import random

# 1. PAGE CONFIG
st.set_page_config(page_title="THE ULTIMATE GAME ZONE", page_icon="🚀")

# 2. BORDERLESS CSS (AGGRESSIVE FIXES)
st.markdown(
    """
    <style>
    /* Main Background */
    .stApp {
        background-color: #000000;
    }
    
    /* Global Bold White Text */
    * {
        color: #ffffff !important;
        font-weight: 900 !important;
    }

    /* Input Boxes and Selectbox: ABSOLUTELY NO BORDERS OR SHADOWS */
    input, select, .st-at, .st-ae, .stTextInput>div>div>input, .stSelectbox>div>div>div, .stSelectbox>div>div>div>div {
        background-color: #1a1a1a !important; 
        border: none !important; /* Forces NO border */
        border-radius: 0px !important; /* Square corners */
        box-shadow: none !important; /* Forces NO shadow */
        caret-color: #ffffff !important; /* Ensure cursor is visible white */
        color: #ffffff !important;
    }

    /* Remove default browser outline when focused (the blue glow when you click) */
    input:focus, .st-at:focus, .st-ae:focus, .stSelectbox:focus, .stButton>button:focus {
        outline: none !important; 
        box-shadow: none !important;
    }

    /* Sidebar: Simple dark separation, no border/shadow */
    section[data-testid="stSidebar"] {
        background-color: #000000 !important;
        box-shadow: none !important;
        border-right: none !important;
    }

    /* Buttons: White background, BLACK text, NO BORDER/SHADOW */
    div.stButton > button:first-child {
        background-color: #000000 !important;
        color: #ffffff !important; /* Forces text to be WHITE */
        border: none !important; /* Forces NO border */
        box-shadow: none !important; /* Forces NO shadow */
        border-radius: 5px;
        padding: 12px 30px;
        font-weight: 900;
        transition: 0.3s;
    }

    div.stButton > button:first-child:hover {
        background-color: #cccccc !important;
        color: #000000 !important;
        transform: none;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Helpers for Sound and Confetti
def confetti_blast():
    st.balloons()

# 3. MAIN APP
st.title("🎮 ULTIMATE GAME HUB")

if 'rps_wins' not in st.session_state:
    st.session_state.rps_wins = 0
    st.session_state.rps_losses = 0
    st.session_state.rps_ties = 0
# Initialize minesweeper state here if needed at start, but best to do in game

option = st.sidebar.selectbox("CHOOSE A GAME", ["Select a Game", "Quiz Game❓", "Rock Paper Scissors🥊", "Number Guessing🤔", "Emoji Minesweeper💎"])

# --- GAME 1: QUIZ ---
if option == "Quiz Game❓":
    st.header("SYSTEM QUIZ")
    q1 = st.text_input("What is the full form of RAM?").lower()
    q2 = st.text_input("What is the full form of SSD?").lower()
    q3 = st.text_input("What is the full form of USB?").lower()
    q4 = st.text_input("What is the full form of GPU?").lower()

    if st.button("SUBMIT ANSWERS"):
        score = 0
        if q1 == "random access memory": score += 1
        if q2 == "solid state drive": score += 1
        if q3 == "universal serial bus": score += 1
        if q4 == "graphics processing unit": score += 1
            
        st.write(f"### SCORE: {score} / 4")
        if score == 4:
            st.success("PERFECT SCORE! 🎉")
            confetti_blast()
        # Removed play_sound calls

# --- GAME 2: ROCK PAPER SCISSORS ---
elif option == "Rock Paper Scissors🥊":
    st.header("ROCK PAPER SCISSORS")
    user_choice = st.selectbox("YOUR MOVE:", ["rock", "paper", "scissors"])
    
    if st.button("FIGHT!"):
        options = ["rock", "paper", "scissors"]
        computer_pick = random.choice(options)
        st.write(f"### COMPUTER CHOSE: {computer_pick.upper()}")
        
        if user_choice == computer_pick:
            st.info("IT'S A TIE!")
            st.session_state.rps_ties += 1
        elif (user_choice == "rock" and computer_pick == "scissors") or \
             (user_choice == "paper" and computer_pick == "rock") or \
             (user_choice == "scissors" and computer_pick == "paper"):
            st.success("YOU WIN!")
            confetti_blast()
            st.session_state.rps_wins += 1
            # Removed play_sound calls
        else:
            st.error("YOU LOST!")
            st.session_state.rps_losses += 1
            # Removed play_sound calls
            
    st.write(f"WINS: {st.session_state.rps_wins} | LOSSES: {st.session_state.rps_losses} | TIES: {st.session_state.rps_ties}")


# --- GAME 3 : NUMBER GUESSING ---
# THIS BLOCK IS NOW CORRECTLY ALIGNED
elif option == "Number Guessing🤔":
    st.header("NUMBER GUESSING GAME")
    # WARNING: This number will change every time the user enters a number unless we use session_state
    if 'number_to_guess' not in st.session_state:
        st.session_state.number_to_guess = random.randint(1, 10)
        st.session_state.guess_message = ""
        
    user_guess = st.number_input("GUESS A NUMBER BETWEEN 1 AND 10", min_value=1, max_value=10, step=1)
    
    if st.button("SUBMIT GUESS"):
        if user_guess == st.session_state.number_to_guess:
            st.session_state.guess_message = "CONGRATULATIONS! YOU GUESSED IT RIGHT! 🎉"
            confetti_blast()
            st.session_state.number_to_guess = random.randint(1, 10) # Reset for next game
        else:
            st.session_state.guess_message = "WRONG GUESS, TRY AGAIN!"
    
    if st.session_state.guess_message:
        st.write(f"### {st.session_state.guess_message}")


# --- GAME 4 : Emoji Minesweeper ---
# THIS BLOCK IS NOW CORRECTLY ALIGNED
elif option == "Emoji Minesweeper💎":
    st.title("💎 Emoji Minesweeper")
    st.write("Find all **5 Diamonds** to win, but avoid the **5 Bombs**!")

    # Setup Game Memory
    if 'mines_board' not in st.session_state:
        items = ["💎"] * 5 + ["💣"] * 5
        random.shuffle(items)
        st.session_state.mines_board = items
        st.session_state.mines_revealed = [False] * 10
        st.session_state.mines_over = False

    # Reset Game
    if st.button("Reset Game Board"):
        for key in ['mines_board', 'mines_revealed', 'mines_over']:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()

    # Game Grid Layout
    col_set1 = st.columns(5)
    col_set2 = st.columns(5)
    all_grid_cols = col_set1 + col_set2

    for i in range(10):
        with all_grid_cols[i]:
            if st.session_state.mines_revealed[i]:
                st.button(st.session_state.mines_board[i], key=f"m_{i}", disabled=True)
            else:
                if st.button("❓", key=f"m_{i}") and not st.session_state.mines_over:
                    st.session_state.mines_revealed[i] = True
                    
                    if st.session_state.mines_board[i] == "💣":
                        st.session_state.mines_over = True
                        st.error("BOOM! You hit a bomb! 💀")
                    elif st.session_state.mines_revealed.count(True) == 5:
                        st.balloons() # Confetti/Balloons
                        st.snow()     # Extra celebration
                        st.success("YOU WON! All diamonds found! 🏆")
                        st.session_state.mines_over = True
                    st.rerun()

elif option == "Select a Game":
    st.write("SELECT A CHALLENGE FROM THE MENU.")
    
st.markdown("---") # Adds a horizontal line
st.write("Created by: **Nabiha Tanveer🌼**")
