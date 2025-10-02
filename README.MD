# AI Voice Facilitator Project: CareerCoach

## Part 1: Ideation & Design

### 1. Facilitator Name & Service

**Facilitator Name:** CareerCoach
**Service/Industry:** CareerCoach operates within the **education sector**, specifically focusing on career services, job readiness, and professional development for students and job seekers.

### 2. Core Purpose & Persona

**Core Purpose:** CareerCoach's primary function is to provide users with actionable advice for their job search, help them practice interview skills, and offer guidance on career pathing. It acts as a personal, on-demand career advisor.

**Persona:** CareerCoach's persona is **motivational, knowledgeable, and professional**. It should sound like an experienced and encouraging career advisor who is invested in the user's success. It is patient, provides clear, structured advice, and always maintains a positive and empowering tone.

### 3. Key User Interactions (5 Example Prompts)

1.  **User:** "CareerCoach, how should I structure my resume to get past automated screening systems?"

    - **AI Response:** Provides a detailed breakdown of a modern resume format, emphasizing keywords and an achievements-focused layout.

2.  **User:** "What are some common behavioral questions I should prepare for in an interview?"

    - **AI Response:** Lists common behavioral questions (e.g., "Tell me about a time you faced a conflict") and suggests using the STAR method to answer them.

3.  **User:** "I'm feeling discouraged in my job search. Can you give me some motivation?"

    - **AI Response:** Offers encouraging words, reframes the job search as a journey of growth, and provides a small, actionable tip to help the user regain momentum.

4.  **User:** "CareerCoach, start a mock interview for me."

    - **AI Response:** Acknowledges the request and begins a simulated interview session with common questions (this is a custom command).

5.  **User:** "Help me practice my 30-second elevator pitch."
    - **AI Response:** Acknowledges the request, explains the goal of an elevator pitch, and starts a 30-second timer for the user to practice (this is a custom command).

### 4. Custom Commands

1.  **`mock interview`**: When a user says "start a mock interview," the AI will not generate a simple text response. Instead, it will trigger special logic that asks a series of pre-defined interview questions one by one, pausing between each to allow the user to speak their answer.

2.  **`elevator pitch`**: When a user mentions practicing an "elevator pitch," the AI will trigger a 30-second timer. It will announce the start of the timer, count down, and then announce when the time is up, allowing the user to practice delivering a concise personal summary.

## How to Run This Project

1.  **Unzip the Project:** Unzip the provided project folder.
2.  **Install Dependencies:** Open a terminal in the project folder and run the following command to install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the Script:** Run the main script directly.
    ```bash
    python voice_facilitator.py
    ```
4.  **Microphone Access:** On the first run, your system may ask for permission to use the microphone. Please grant access.

**Note:** For ease of testing, the Google Gemini API key has been included directly in the `voice_facilitator.py` script.
