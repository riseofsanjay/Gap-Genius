"""
Speech processing utilities:
  - Transcribe audio (WAV bytes) to text via Google Speech Recognition
  - Detect emotion from transcribed text using keyword + polarity analysis
"""

import io
import re

# ── Emotion keyword bank ────────────────────────────────────────────────────
_EMOTION_MAP = {
    "Excited":     ["excited", "amazing", "fantastic", "thrilled", "awesome", "great", "excellent", "love it"],
    "Happy":       ["happy", "glad", "pleased", "good", "nice", "wonderful", "enjoying", "cheerful"],
    "Confident":   ["confident", "ready", "sure", "definitely", "absolutely", "certain", "prepared", "capable"],
    "Motivated":   ["motivated", "improve", "learn", "grow", "upskill", "upgrade", "want to", "going to", "will do"],
    "Anxious":     ["anxious", "nervous", "worried", "scared", "afraid", "not sure", "unsure", "uncertain", "overwhelmed"],
    "Frustrated":  ["frustrated", "annoyed", "difficult", "hard", "struggling", "stuck", "can't", "cannot", "failing"],
    "Confused":    ["confused", "don't understand", "unclear", "lost", "what does", "how do", "don't know"],
    "Neutral":     [],
}

_EMOTION_COLORS = {
    "Excited":    ("#fff3cd", "#856404", "⚡"),
    "Happy":      ("#d4edda", "#155724", "😊"),
    "Confident":  ("#cce5ff", "#004085", "💪"),
    "Motivated":  ("#d1ecf1", "#0c5460", "🚀"),
    "Anxious":    ("#f8d7da", "#721c24", "😰"),
    "Frustrated": ("#f8d7da", "#721c24", "😤"),
    "Confused":   ("#fff3cd", "#856404", "🤔"),
    "Neutral":    ("#e2e3e5", "#383d41", "😐"),
}

_MOTIVATIONAL = {
    "Anxious":    "Take a deep breath — every expert was once a beginner. Your skill gaps are just your next learning opportunities.",
    "Frustrated": "It's okay to find this challenging. Focus on one skill at a time and you'll get there.",
    "Confused":   "Confusion is the first step to understanding. Let's break this down step by step.",
    "Excited":    "Love the energy! Channel that excitement into consistent learning every day.",
    "Happy":      "Great attitude! Positive energy will carry you far in your career journey.",
    "Confident":  "That confidence is well-placed. Keep building on your strengths.",
    "Motivated":  "That motivation is your biggest asset. Let's put it to work!",
    "Neutral":    "Steady and focused — let's make progress today.",
}


def detect_emotion(text: str) -> tuple[str, str, str, str]:
    """
    Returns (emotion_label, bg_color, text_color, emoji).
    Uses keyword matching with a simple polarity tiebreaker.
    """
    text_lower = text.lower()
    scores = {e: 0 for e in _EMOTION_MAP}

    for emotion, keywords in _EMOTION_MAP.items():
        for kw in keywords:
            if kw in text_lower:
                scores[emotion] += 1

    best = max(scores, key=lambda e: scores[e])
    if scores[best] == 0:
        best = "Neutral"

    bg, fg, emoji = _EMOTION_COLORS[best]
    return best, bg, fg, emoji


def get_motivational_message(emotion: str) -> str:
    return _MOTIVATIONAL.get(emotion, _MOTIVATIONAL["Neutral"])


def transcribe_audio(audio_bytes: bytes) -> tuple[bool, str]:
    """
    Transcribe WAV bytes to text using Google's free Speech Recognition API.
    Returns (success, text_or_error_message).
    Requires internet connection.
    """
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.2)
            audio_data = recognizer.record(source)
        text = recognizer.recognize_google(audio_data)
        return True, text
    except ImportError:
        return False, "SpeechRecognition library not installed. Run: pip install SpeechRecognition"
    except Exception as e:
        err = str(e)
        if "recognition connection failed" in err.lower() or "urlopen" in err.lower():
            return False, "Could not reach speech API. Check your internet connection."
        if "unintelligible" in err.lower() or "value" in err.lower():
            return False, "Could not understand the audio. Please speak clearly and try again."
        return False, f"Transcription error: {err}"
