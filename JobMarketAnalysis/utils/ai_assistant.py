"""
GapGenius — context-aware rule-based assistant.
Knows the user's profile, skill gaps, and detected emotion.
Responses feel personal because they use real session data.
"""

from __future__ import annotations
import random
import re
from datetime import datetime


class GapGenius:
    def __init__(self, user: dict, skill_gaps: list[str] | None = None,
                 target_role: str | None = None, emotion: str = "Neutral"):
        self.name = user.get("name", "there").split()[0]
        self.target_role = target_role or user.get("target_role", "your target role")
        self.experience = user.get("experience", "some experience")
        self.current_role = user.get("current_role", "your current role")
        self.skill_gaps = skill_gaps or []
        self.emotion = emotion

    def respond(self, user_message: str) -> str:
        msg = user_message.lower().strip()

        # Greeting
        if re.search(r"\b(hi|hello|hey|good morning|good evening|what's up)\b", msg):
            return self._greeting()

        # Emotion-specific support
        if re.search(r"\b(stressed|overwhelmed|giving up|too hard|can't do|hopeless)\b", msg):
            return self._support_message()

        # Skill gap questions
        if re.search(r"\b(skill gap|missing skill|what skill|which skill|need to learn)\b", msg):
            return self._skill_gap_response()

        # Course / learning questions
        if re.search(r"\b(course|learn|study|tutorial|resource|where to start|how to learn)\b", msg):
            return self._learning_path_response()

        # Resume questions
        if re.search(r"\b(resume|cv|improve my resume|fix my resume)\b", msg):
            return self._resume_tips()

        # Timeline / how long
        if re.search(r"\b(how long|timeline|when|ready|months|weeks)\b", msg):
            return self._timeline_response()

        # Job / interview questions
        if re.search(r"\b(job|interview|apply|hiring|get hired|salary)\b", msg):
            return self._job_advice()

        # Progress / motivation
        if re.search(r"\b(progress|motivat|encourage|keep going|advice|tip)\b", msg):
            return self._motivation()

        # Thank you
        if re.search(r"\b(thanks|thank you|appreciate|helpful)\b", msg):
            return random.choice([
                f"You're welcome, {self.name}! I'm rooting for you all the way. 🌟",
                f"Happy to help, {self.name}! Keep pushing forward.",
                f"Anytime, {self.name}! That's what I'm here for. Now go learn something! 🚀",
            ])

        # About the AI
        if re.search(r"\b(who are you|what are you|your name|about you)\b", msg):
            return (
                f"I'm **GapGenius**, your personal career coach! I've analyzed your resume, "
                f"know your target role is **{self.target_role}**, and I'm here to guide you "
                f"every step of the way — from skill gaps to job offers. Ask me anything!"
            )

        # Default — contextual fallback
        return self._contextual_fallback(user_message)

    # ── Response builders ──────────────────────────────────────────────────

    def _greeting(self) -> str:
        hour = datetime.now().hour
        time_greeting = "Good morning" if hour < 12 else ("Good afternoon" if hour < 17 else "Good evening")
        emotion_line = {
            "Anxious":   f"I can sense you might be a little nervous — that's completely okay, {self.name}.",
            "Frustrated":f"I hear you, {self.name}. Let's work through this together.",
            "Excited":   f"Love your energy today, {self.name}!",
            "Motivated": f"You're clearly fired up today, {self.name} — let's channel that!",
        }.get(self.emotion, f"Great to see you, {self.name}!")

        gaps_line = (
            f"You still have **{len(self.skill_gaps)} skills to pick up** for {self.target_role}: "
            f"{', '.join(self.skill_gaps[:3])}{'...' if len(self.skill_gaps) > 3 else ''}."
            if self.skill_gaps else
            f"Your resume looks great for {self.target_role}! Let's get you interview-ready."
        )
        return (
            f"{time_greeting}, {self.name}! 👋 {emotion_line}\n\n"
            f"{gaps_line}\n\n"
            f"What would you like to work on today?"
        )

    def _skill_gap_response(self) -> str:
        if not self.skill_gaps:
            return (
                f"Great news, {self.name}! Based on your resume, you already cover the core skills "
                f"for **{self.target_role}**. Focus on deepening expertise in your strongest areas "
                f"and preparing for behavioural interviews."
            )
        top3 = self.skill_gaps[:3]
        rest = self.skill_gaps[3:]
        response = (
            f"For **{self.target_role}**, your biggest skill gaps right now are:\n\n"
            + "".join(f"- **{s}**\n" for s in top3)
        )
        if rest:
            response += f"\nAlso worth adding later: {', '.join(rest)}.\n"
        response += (
            f"\nI'd recommend starting with **{top3[0]}** since it appears in most "
            f"{self.target_role} job descriptions. Head to the **Resume Analyzer** tab "
            f"for specific course recommendations!"
        )
        return response

    def _learning_path_response(self) -> str:
        if not self.skill_gaps:
            return (
                f"Since you've covered the core skills, {self.name}, focus on **advanced topics**: "
                f"system design, contributing to open source, and building portfolio projects for {self.target_role}."
            )
        first = self.skill_gaps[0]
        return (
            f"Here's a suggested learning order for **{self.target_role}**, {self.name}:\n\n"
            f"1. Start with **{self.skill_gaps[0]}** — highest priority gap.\n"
            + (f"2. Then move to **{self.skill_gaps[1]}**.\n" if len(self.skill_gaps) > 1 else "")
            + (f"3. Follow with **{self.skill_gaps[2]}**.\n" if len(self.skill_gaps) > 2 else "")
            + f"\nFor **{first}**, I recommend starting on **Coursera** or **Kaggle** (free). "
            f"Go to the **Resume Analyzer** page and scroll to the course cards for direct links!"
        )

    def _resume_tips(self) -> str:
        tips = [
            "Use strong action verbs: *built*, *designed*, *optimised*, *deployed*.",
            "Quantify achievements: 'Improved model accuracy by 12%' beats 'Improved model'.",
            f"Add a **Skills** section listing the exact keywords for {self.target_role}.",
            "Keep it to one page if you have under 5 years of experience.",
            "Tailor your summary/objective to each job description.",
        ]
        return (
            f"Here are my top resume tips for landing a **{self.target_role}** role, {self.name}:\n\n"
            + "".join(f"- {t}\n" for t in tips)
            + f"\nAlso make sure to add any missing skills from your gap analysis — "
            f"ATS systems scan for keywords!"
        )

    def _timeline_response(self) -> str:
        n = len(self.skill_gaps)
        if n == 0:
            est = "You could start applying **right now**!"
        elif n <= 2:
            est = "With focused effort, you could be **job-ready in 4-8 weeks**."
        elif n <= 4:
            est = "Realistically, plan for **2-3 months** of consistent study."
        else:
            est = "You're looking at a **3-6 month** learning journey — totally achievable!"

        return (
            f"Based on your {n} skill gap(s) for **{self.target_role}**, {self.name}:\n\n"
            f"{est}\n\n"
            f"The key is **consistency** — even 1 hour per day compounds quickly. "
            f"Break each skill into small weekly goals and track your progress here!"
        )

    def _job_advice(self) -> str:
        return (
            f"Here's how to land your **{self.target_role}** job, {self.name}:\n\n"
            f"1. **Close the skill gaps** — use the courses on the Resume Analyzer page.\n"
            f"2. **Build a portfolio** — 2-3 strong GitHub projects beat 10 mediocre ones.\n"
            f"3. **Optimise LinkedIn** — recruiters come to you when your profile is complete.\n"
            f"4. **Network actively** — 70% of jobs are filled through connections.\n"
            f"5. **Apply strategically** — target roles where you meet 70%+ of requirements.\n\n"
            f"Would you like specific advice on any of these steps?"
        )

    def _motivation(self) -> str:
        quotes = [
            "\"The expert in anything was once a beginner.\" — Helen Hayes",
            "\"It does not matter how slowly you go as long as you do not stop.\" — Confucius",
            "\"Every skill you acquire doubles your odds of success.\" — Scott Adams",
            "\"You don't have to be great to start, but you have to start to be great.\" — Zig Ziglar",
        ]
        return (
            f"{self.name}, progress is progress — no matter the pace. 💪\n\n"
            f"{random.choice(quotes)}\n\n"
            f"You've already taken the most important step by analysing your gaps. "
            f"Now just pick **one skill**, find **one course**, and start **today**."
        )

    def _support_message(self) -> str:
        return (
            f"Hey {self.name}, it's okay to feel this way — career growth is genuinely challenging. "
            f"But here's the truth: **you don't need to learn everything at once.**\n\n"
            f"Just focus on **one skill this week**: {self.skill_gaps[0] if self.skill_gaps else 'your top priority'}. "
            f"Small, consistent wins build momentum. I'm here with you every step of the way. 🤝"
        )

    def _contextual_fallback(self, original: str) -> str:
        responses = [
            f"That's an interesting question, {self.name}! To give you the best answer, could you tell me more about what specifically you're trying to figure out about your path to **{self.target_role}**?",
            f"I'm focused on your career journey to **{self.target_role}**, {self.name}. Try asking me about your skill gaps, course recommendations, resume tips, or job search strategy!",
            f"Good question! I'd suggest heading to the **Resume Analyzer** page if you haven't already — it gives a detailed breakdown for **{self.target_role}**. Or ask me something more specific!",
        ]
        return random.choice(responses)
