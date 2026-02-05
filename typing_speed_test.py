# ===================================================================
# TYPING SPEED TEST - A Simple Python Project for Class 7 Students
# ===================================================================
# This program tests how fast a student can type accurately
# It measures: Time taken, Words Per Minute (WPM), and Accuracy %
# ===================================================================

# Import tkinter library for creating the user interface (GUI)
import tkinter as tk
from tkinter import messagebox
import time
import random

# ===================================================================
# PART 1: Create Sample Sentences for Typing Practice
# ===================================================================

# List of easy sentences for students to type
sample_sentences = [
    "The quick brown fox jumps over the lazy dog",
    "Python is a great programming language",
    "I love learning computer science",
    "Typing speed improves with practice",
    "Learning is fun and exciting",
    "Technology shapes our future",
    "Practice makes perfect in typing",
    "Students can improve their skills",
    "Computers help us learn faster",
    "Speed and accuracy are both important"
]

# ===================================================================
# PART 2: Create Variables to Track the Test
# ===================================================================

# These variables store information during the test
test_started = False          # Has the student started typing?
start_time = None             # When did the test start? (store the time)
current_sentence = ""         # What sentence must the student type?
test_completed = False        # Is the test finished?


# ===================================================================
# PART 3: Functions to Handle the Typing Test
# ===================================================================

def select_random_sentence():
    """
    This function picks a random sentence from our list
    and displays it on the screen
    """
    global current_sentence
    # Pick a random sentence from the list
    current_sentence = random.choice(sample_sentences)
    # Show the sentence in the label
    sentence_label.config(text=f"Type this sentence:\n{current_sentence}")
    # Clear the typing area (text box) so student can start fresh
    typing_area.delete(1.0, tk.END)
    typing_area.focus()  # Put cursor in the typing area


def on_student_types(event):
    """
    This function runs whenever the student types something
    It checks if they are starting a new test
    """
    global test_started, start_time, test_completed
    
    # If test is already completed, don't let them type more
    if test_completed:
        return
    
    # If test hasn't started yet, start it now!
    if not test_started:
        test_started = True
        start_time = time.time()  # Record the current time (in seconds)
        result_label.config(text="Test started! Keep typing...")
    
    # Check if student pressed Enter (finished typing)
    # event.keysym == 'Return' means the Enter key was pressed
    if event.keysym == 'Return':
        finish_test()  # Go to the finish_test function


def finish_test():
    """
    This function runs when the student finishes the test
    It calculates WPM and Accuracy
    """
    global test_started, test_completed
    
    # Make sure test was started
    if not test_started:
        messagebox.showwarning("Warning", "Please start typing first!")
        return
    
    # Stop the test
    test_completed = True
    test_started = False
    
    # Get what the student typed (from the text box)
    typed_text = typing_area.get(1.0, tk.END).strip()
    
    # If student didn't type anything, show error
    if not typed_text:
        messagebox.showwarning("Empty!", "Please type something!")
        test_completed = False
        return
    
    # ===================================================
    # CALCULATE TIME TAKEN
    # ===================================================
    end_time = time.time()  # Get the current time (in seconds)
    time_taken = end_time - start_time  # How many seconds did it take?
    
    # ===================================================
    # CALCULATE WORDS PER MINUTE (WPM)
    # ===================================================
    # Formula: (Total words typed / Time in minutes)
    # We divide typed_text by spaces to count words
    # We divide time_taken by 60 to convert seconds to minutes
    total_words = len(typed_text.split())
    time_in_minutes = time_taken / 60
    
    # Avoid dividing by zero (if test took less than 1 second)
    if time_in_minutes < 0.016:  # Less than 1 second
        wpm = 0
    else:
        wpm = total_words / time_in_minutes
    
    # ===================================================
    # CALCULATE ACCURACY PERCENTAGE
    # ===================================================
    # Formula: (Correct characters / Total characters typed) × 100
    correct_characters = 0
    
    # Compare each character the student typed with the correct sentence
    # Go through each position in the typed text
    for i in range(len(typed_text)):
        # Check if there is a character at position i in the correct sentence
        if i < len(current_sentence):
            # If the typed character matches the correct character, count it
            if typed_text[i] == current_sentence[i]:
                correct_characters += 1
    
    # Calculate accuracy as a percentage
    accuracy = (correct_characters / len(typed_text)) * 100
    
    # ===================================================
    # DISPLAY THE RESULTS
    # ===================================================
    # Round the numbers to 2 decimal places (2 numbers after the dot)
    wpm = round(wpm, 2)
    accuracy = round(accuracy, 2)
    time_taken = round(time_taken, 2)
    
    # Create a friendly message
    if accuracy >= 95:
        message = "🎉 Great job! Excellent typing!"
    elif accuracy >= 85:
        message = "👍 Good work! Keep practicing!"
    elif accuracy >= 75:
        message = "📚 Nice effort! Practice more!"
    else:
        message = "💪 Keep trying! You'll improve!"
    
    # Show all results in the result label
    results_text = f"""
    ╔════════════════════════════╗
    ║    TEST RESULTS READY!     ║
    ╠════════════════════════════╣
    ║ Time Taken: {time_taken} seconds    ║
    ║ Words Per Minute: {wpm} WPM      ║
    ║ Accuracy: {accuracy}%           ║
    ║ {message}       ║
    ╚════════════════════════════╝
    """
    
    result_label.config(text=results_text, fg="darkgreen", font=("Arial", 12, "bold"))
    
    # Make the text box read-only so student can see what they typed
    typing_area.config(state=tk.DISABLED)


def restart_test():
    """
    This function resets everything and starts a new test
    """
    global test_started, start_time, test_completed
    
    # Reset all variables
    test_started = False
    start_time = None
    test_completed = False
    
    # Make the text box writable again
    typing_area.config(state=tk.NORMAL)
    
    # Pick a new sentence
    select_random_sentence()
    
    # Clear the results
    result_label.config(text="Ready to test your typing speed?", fg="navy", font=("Arial", 12))


# ===================================================================
# PART 4: Create the Graphical User Interface (GUI)
# ===================================================================

# Create the main window
root = tk.Tk()
root.title("Typing Speed Test - Class 7 Edition")
root.geometry("700x600")
root.config(bg="lightblue")

# Make the window look nice
root.resizable(False, False)

# ===================================================
# Title at the top
# ===================================================
title_label = tk.Label(
    root,
    text="⌨️ TYPING SPEED TEST ⌨️",
    font=("Arial", 24, "bold"),
    bg="lightblue",
    fg="darkblue"
)
title_label.pack(pady=15)

# ===================================================
# Show the sentence to type
# ===================================================
sentence_label = tk.Label(
    root,
    text="Press a button to start",
    font=("Arial", 14, "bold"),
    bg="lightyellow",
    fg="darkred",
    wraplength=600,
    justify="center"
)
sentence_label.pack(pady=10, padx=10, fill="x")

# ===================================================
# Text area where student types
# ===================================================
# Label to show what this text box is for
typing_instruction = tk.Label(
    root,
    text="Type the sentence here:",
    font=("Arial", 12),
    bg="lightblue",
    fg="darkblue"
)
typing_instruction.pack()

# The text box itself
typing_area = tk.Text(
    root,
    height=5,
    width=50,
    font=("Arial", 14),
    bg="white",
    fg="black",
    borderwidth=3,
    relief="solid"
)
typing_area.pack(pady=10, padx=20, fill="both", expand=True)

# Bind the key press event to our function
# This means: whenever a key is pressed in the text box, call on_student_types
typing_area.bind("<KeyRelease>", on_student_types)

# ===================================================
# Result display area
# ===================================================
result_label = tk.Label(
    root,
    text="Ready to test your typing speed?",
    font=("Arial", 12),
    bg="lightblue",
    fg="navy"
)
result_label.pack(pady=10)

# ===================================================
# Buttons for student control
# ===================================================
# Create a frame (container) for buttons
button_frame = tk.Frame(root, bg="lightblue")
button_frame.pack(pady=15)

# START BUTTON - Begin the test
start_button = tk.Button(
    button_frame,
    text="🚀 START TEST",
    font=("Arial", 12, "bold"),
    bg="green",
    fg="white",
    padx=15,
    pady=10,
    command=select_random_sentence,
    relief="raised",
    borderwidth=3
)
start_button.pack(side="left", padx=10)

# RESTART BUTTON - Start over
restart_button = tk.Button(
    button_frame,
    text="🔄 RESTART",
    font=("Arial", 12, "bold"),
    bg="orange",
    fg="white",
    padx=15,
    pady=10,
    command=restart_test,
    relief="raised",
    borderwidth=3
)
restart_button.pack(side="left", padx=10)

# EXIT BUTTON - Close the program
exit_button = tk.Button(
    button_frame,
    text="❌ EXIT",
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
    padx=15,
    pady=10,
    command=root.quit,
    relief="raised",
    borderwidth=3
)
exit_button.pack(side="left", padx=10)

# ===================================================
# Instructions at the bottom
# ===================================================
instructions = tk.Label(
    root,
    text="Instructions: Click START, then type the sentence and press ENTER",
    font=("Arial", 9, "italic"),
    bg="lightblue",
    fg="darkblue"
)
instructions.pack(pady=5)

# ===================================================================
# PART 5: Start the Program
# ===================================================================

# Run the program (keep the window open and waiting for clicks)
root.mainloop()

# Program ends when user closes the window

# ===================================================================
# END OF PROGRAM
# ===================================================================
