# Project 3: Cyber-UI Tech Stack Recommender & Upskilling Engine

A premium, desktop-driven recommendation platform built with CustomTkinter. The system applies logical vector weights against user input skills, real-time interest indices, and target career goals to compute dynamic compatibility scores, map missing core competencies, and output precise educational roadmaps.

---

## 🛠️ Tech Stack & Key Architectural Highlights
- **GUI Ecosystem:** `customtkinter` (Dark mode configuration featuring Deep Midnight Slate and Neon Cyan styling tokens).
- **Core Engineering:** Matrix logical intersections via set tracking (`set(selected_skills) & set(data["skills"])`).
- **Dynamic Scoring Weights:**
  - Skill overlap match: +20% per node
  - Domain interest alignment: +25%
  - Direct career destination targeting: +15%
- **Modular Widgets:** Includes asynchronous execution loops, embedded progress trackers, `CTkScrollableFrame` asset management, and responsive dynamic window cleansers.

---

## 📂 Repository Matrix
- `recommendationsystem.py` — The standalone core application mapping localized roles (Data Scientist, Backend Dev, DevOps, ML Engineer, Cyber Security Analyst) and building the functional UI interface.

---

## 🚀 Local Execution & Dependencies Setup

Before triggering the application runtime, ensure you install the necessary UI rendering dependency:

```bash
# Install CustomTkinter styling engine
pip install customtkinter

# Launch the visual recommendation matrix
python "recommendationsystem.py"
