import customtkinter as ctk
import random

# --- CONFIGURATION & COLORS ---
ctk.set_appearance_mode("dark")
# Define custom colors for states
COLOR_NEUTRAL = "#34495E"  # Dark Blue-Gray (Start)
COLOR_HIGH = "#E67E22"     # Orange (Too High)
COLOR_LOW = "#F1C40F"      # Yellow (Too Low)
COLOR_WIN = "#2ECC71"      # Green (Win)
COLOR_BG = "#212121"       # Darkest Background

# --- GLOBAL VARIABLES ---
secret_number = 0
attempts = 0
game_active = False

# --- FUNCTIONS ---


def start_new_game():
    """Resets everything for a fresh game"""
    global secret_number, attempts, game_active
    secret_number = random.randint(1, 100)
    attempts = 0
    game_active = True

    # Reset UI elements to starting state
    lbl_attempts.configure(text="Attempts: 0")

    # Reset central display card
    display_card.configure(fg_color=COLOR_NEUTRAL)
    lbl_big_result.configure(text="??", text_color="white")
    lbl_small_hint.configure(
        text="Guess between 1 - 100", text_color="#BDC3C7")

    # Reset inputs
    entry_guess.delete(0, "end")
    entry_guess.configure(state="normal", placeholder_text="#")
    btn_action.configure(text="GUESS", fg_color="#3B8ED0",
                         hover_color="#2980B9")
    entry_guess.focus()  # Auto-focus on the textbox

    print(f"Debug: Secret number is {secret_number}")


def check_guess(event=None):
    """Main game logic triggered by button click or Enter key"""
    global attempts, game_active

    if not game_active:
        start_new_game()  # If game is over, button click starts a new one
        return

    user_input = entry_guess.get()
    if not user_input:
        return

    try:
        guess = int(user_input)
        attempts += 1
        lbl_attempts.configure(text=f"Attempts: {attempts}")

        # --- THE LOGIC & UI UPDATE ---
        if guess < secret_number:
            # TOO LOW STATE
            display_card.configure(fg_color=COLOR_LOW)
            # Dark text on light bg
            lbl_big_result.configure(text=f"{guess}", text_color="#212121")
            lbl_small_hint.configure(
                text="TOO LOW! Try Higher ▲", text_color="#212121")
            entry_guess.delete(0, "end")

        elif guess > secret_number:
            # TOO HIGH STATE
            display_card.configure(fg_color=COLOR_HIGH)
            lbl_big_result.configure(text=f"{guess}", text_color="white")
            lbl_small_hint.configure(
                text="TOO HIGH! Try Lower ▼", text_color="white")
            entry_guess.delete(0, "end")

        else:
            # WIN STATE
            game_active = False
            display_card.configure(fg_color=COLOR_WIN)
            lbl_big_result.configure(text="WIN!", text_color="white")
            lbl_small_hint.configure(
                text=f"Found the number in {attempts} tries!", text_color="white")

            # Update controls for restart
            entry_guess.configure(state="disabled", placeholder_text="")
            btn_action.configure(
                text="PLAY AGAIN", fg_color=COLOR_WIN, hover_color="#27AE60")

    except ValueError:
        # Error State
        display_card.configure(fg_color="#C0392B")  # Red
        lbl_big_result.configure(text="ERR", text_color="white")
        lbl_small_hint.configure(
            text="Please enter numbers only.", text_color="white")
        entry_guess.delete(0, "end")


# --- UI CONSTRUCTION ---
root = ctk.CTk()
root.title("Number Guesser Pro")
root.geometry("450x650")
root.configure(fg_color=COLOR_BG)  # Set main background color
root.resizable(False, False)

# 1. HEADER SECTION (Title & Attempts)
header_frame = ctk.CTkFrame(root, fg_color="transparent")
header_frame.pack(pady=(30, 10), padx=30, fill="x")

lbl_title = ctk.CTkLabel(header_frame, text="NUMBER CRUNCHER", font=(
    "Roboto", 20, "bold"), text_color="white")
lbl_title.pack(side="left")

lbl_attempts = ctk.CTkLabel(header_frame, text="Attempts: 0", font=(
    "Roboto", 16), text_color="#BDC3C7")
lbl_attempts.pack(side="right")


# 2. MAIN DISPLAY CARD (The "Hero" Section)
# This is a large rounded frame that changes color based on feedback
display_card = ctk.CTkFrame(
    root, fg_color=COLOR_NEUTRAL, corner_radius=40, height=250)
display_card.pack(pady=30, padx=30, fill="x")
# Prevents frame from shrinking to fit content
display_card.pack_propagate(False)

# The big number display
lbl_big_result = ctk.CTkLabel(display_card, text="??", font=(
    "Roboto", 80, "bold"), text_color="white")
lbl_big_result.pack(expand=True, pady=(40, 0))

# The smaller hint text below it
lbl_small_hint = ctk.CTkLabel(
    display_card, text="Guess between 1 - 100", font=("Roboto", 18), text_color="#BDC3C7")
lbl_small_hint.pack(side="bottom", pady=(0, 40))


# 3. CONTROL SECTION (Input & Button)
control_frame = ctk.CTkFrame(root, fg_color="transparent")
control_frame.pack(pady=20, fill="x", padx=50)

entry_guess = ctk.CTkEntry(
    control_frame,
    placeholder_text="#",
    justify="center",
    font=("Roboto", 30),
    height=60,
    corner_radius=15,
    border_width=2,
    border_color="#34495E"
)
entry_guess.pack(fill="x", pady=(0, 20))
entry_guess.bind("<Return>", check_guess)  # Press Enter to submit

btn_action = ctk.CTkButton(
    control_frame,
    text="GUESS",
    font=("Roboto", 20, "bold"),
    height=60,
    corner_radius=30,  # Highly rounded button
    fg_color="#3B8ED0",
    command=check_guess
)
btn_action.pack(fill="x")

# Start the game loop
start_new_game()
root.mainloop()
