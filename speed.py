
from level import easy_level, med_level, hard_level

def writing_speed(user_input: str, level_text: str, duration: int):
    total_chars = len(user_input)
    minutes = duration / 60
    user_words = user_input.strip().split()
    ref_words = level_text.strip().split()

    # Gross WPM
    WPM = (total_chars / 5) / minutes if minutes > 0 else 0

    # Accuracy
    correct = sum(1 for uw, rw in zip(user_words, ref_words) if uw == rw)
    accuracy = (correct / len(user_words) * 100) if user_words else 0

    return {
        "WPM": round(WPM, 2),
        "Accuracy": round(accuracy, 2)
    }


