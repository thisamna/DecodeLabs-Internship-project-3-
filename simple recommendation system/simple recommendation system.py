import customtkinter as ctk

COLOR_BG = "#0F172A"          # Deep Midnight Slate
COLOR_PANEL = "#1E293B"       # Sleek Slate Blue
COLOR_CARD = "#111827"        # Dark Card Contrast
COLOR_CYAN = "#06B6D4"        # Neon Cyan Accent
COLOR_PURPLE = "#8B5CF6"      # Electric Purple Accent
COLOR_ORANGE = "#F59E0B"      # Bright Amber Orange
COLOR_RED = "#EF4444"         # Vibrant Red
COLOR_TEXT = "#F8FAFC"        # Ghost White for Readability

ctk.set_appearance_mode("dark")

app = ctk.CTk()
app.title("Tech Stack Recommender")
app.geometry("1200x800")
app.configure(fg_color=COLOR_BG)

roles = {
    "Data Scientist": {
        "skills": ["Python", "SQL", "Machine Learning"],
        "interests": ["Data Science", "AI/ML"],
        "stack": ["Python", "Pandas", "NumPy", "Scikit-Learn", "Jupyter Notebook", "SQL"],
        "roadmap": ["Python Basics", "Data Analysis", "Statistics", "Machine Learning", "Deep Learning"]
    },
    "Backend Developer": {
        "skills": ["Java", "Python", "SQL"],
        "interests": ["Web Development"],
        "stack": ["Java", "Spring Boot", "MySQL", "REST APIs", "Git", "Docker"],
        "roadmap": ["Programming Fundamentals", "OOP", "Database Design", "Spring Boot", "REST APIs"]
    },
    "DevOps Engineer": {
        "skills": ["AWS", "Docker", "Kubernetes", "Git"],
        "interests": ["Cloud Computing"],
        "stack": ["AWS", "Docker", "Kubernetes", "Jenkins", "GitHub Actions"],
        "roadmap": ["Linux", "Git", "Docker", "Kubernetes", "CI/CD"]
    },
    "Machine Learning Engineer": {
        "skills": ["Python", "Machine Learning", "Docker"],
        "interests": ["AI/ML"],
        "stack": ["Python", "TensorFlow", "PyTorch", "Docker", "MLflow"],
        "roadmap": ["Python", "ML Algorithms", "TensorFlow", "PyTorch", "MLOps"]
    },
    "Cyber Security Analyst": {
        "skills": ["Python", "Git"],
        "interests": ["Cyber Security"],
        "stack": ["Linux", "Wireshark", "Burp Suite", "Python", "Nmap"],
        "roadmap": ["Networking", "Linux", "Security Basics", "Ethical Hacking", "Pen Testing"]
    }
}

skills = ["Python", "SQL", "Java", "Machine Learning", "AWS", "Docker", "Kubernetes", "Git"]
interests = ["Web Development", "Data Science", "AI/ML", "Cloud Computing", "Cyber Security"]

title = ctk.CTkLabel(
    app,
    text="🚀 TECH STACK RECOMMENDER",
    font=("Arial", 34, "bold"),
    text_color=COLOR_CYAN
)
title.pack(pady=15)

main_frame = ctk.CTkFrame(app, fg_color="transparent")
main_frame.pack(fill="both", expand=True, padx=15, pady=10)

left_panel = ctk.CTkFrame(main_frame, fg_color=COLOR_PANEL, corner_radius=12, width=320)
left_panel.pack(side="left", fill="y", padx=10, pady=10)
left_panel.pack_propagate(False) # Size fixed rakhne ke liye

left_scroll = ctk.CTkScrollableFrame(left_panel, fg_color="transparent", corner_radius=0)
left_scroll.pack(side="top", fill="both", expand=True, padx=5, pady=(5, 0))

ctk.CTkLabel(
    left_scroll,
    text="Choose Your Skills",
    font=("Arial", 22, "bold"),
    text_color=COLOR_TEXT
).pack(pady=(15, 10))

skill_vars = {}
for skill in skills:
    var = ctk.BooleanVar()
    chk = ctk.CTkCheckBox(
        left_scroll,
        text=skill,
        variable=var,
        text_color=COLOR_TEXT,
        fg_color=COLOR_CYAN,
        hover_color=COLOR_PURPLE
    )
    chk.pack(anchor="w", padx=25, pady=6)
    skill_vars[skill] = var

ctk.CTkLabel(
    left_scroll,
    text="Interests",
    font=("Arial", 22, "bold"),
    text_color=COLOR_TEXT
).pack(pady=(20, 5))

interest_menu = ctk.CTkOptionMenu(
    left_scroll,
    values=interests,
    fg_color=COLOR_CARD,
    button_color=COLOR_PURPLE,
    button_hover_color=COLOR_CYAN,
    text_color=COLOR_TEXT,
    dropdown_text_color=COLOR_TEXT,
    dropdown_fg_color=COLOR_CARD
)
interest_menu.pack(pady=10, padx=20, fill="x")

ctk.CTkLabel(
    left_scroll,
    text="Career Goal",
    font=("Arial", 22, "bold"),
    text_color=COLOR_TEXT
).pack(pady=(15, 5))

goal_menu = ctk.CTkOptionMenu(
    left_scroll,
    values=["Any"] + list(roles.keys()),
    fg_color=COLOR_CARD,
    button_color=COLOR_PURPLE,
    button_hover_color=COLOR_CYAN,
    text_color=COLOR_TEXT,
    dropdown_text_color=COLOR_TEXT,
    dropdown_fg_color=COLOR_CARD
)
goal_menu.pack(pady=10, padx=20, fill="x")

button_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
button_frame.pack(side="bottom", fill="x", pady=15, padx=20)

ctk.CTkFrame(button_frame, fg_color=COLOR_BG, height=2).pack(fill="x", pady=(0, 10))

ctk.CTkButton(
    button_frame,
    text="🔍 Recommend",
    font=("Arial", 16, "bold"),
    height=40,
    fg_color=COLOR_CYAN,
    text_color=COLOR_CARD,       
    hover_color=COLOR_PURPLE,
    command=lambda: recommend()  
).pack(pady=5, fill="x")

ctk.CTkButton(
    button_frame,
    text="🗑 Clear All",
    font=("Arial", 15, "bold"),
    height=36,
    fg_color=COLOR_PURPLE,
    text_color=COLOR_TEXT,
    hover_color=COLOR_CYAN,
    command=lambda: clear_all()
).pack(pady=5, fill="x")

ctk.CTkButton(
    button_frame,
    text="❌ Exit App",
    font=("Arial", 15, "bold"),
    height=36,
    fg_color=COLOR_RED,
    text_color=COLOR_TEXT,
    hover_color="#B91C1C",       
    command=app.destroy
).pack(pady=5, fill="x")

right_frame = ctk.CTkFrame(main_frame, fg_color=COLOR_PANEL, corner_radius=12)
right_frame.pack(side="right", fill="both", expand=True, padx=10, pady=10)

results_area = ctk.CTkScrollableFrame(right_frame, fg_color="transparent")
results_area.pack(fill="both", expand=True, padx=10, pady=10)

def clear_results():
    for widget in results_area.winfo_children():
        widget.destroy()

def recommend():
    clear_results()

    selected_skills = [skill for skill, var in skill_vars.items() if var.get()]

    if len(selected_skills) == 0:
        ctk.CTkLabel(
            results_area,
            text="⚠ Please select at least one skill.",
            font=("Arial", 18, "bold"),
            text_color=COLOR_RED
        ).pack(pady=40)
        return

    selected_interest = interest_menu.get()
    selected_goal = goal_menu.get()

    results = []
    for role, data in roles.items():
        score = 0
        matches = len(set(selected_skills) & set(data["skills"]))
        score += matches * 20

        if selected_interest in data["interests"]:
            score += 25
        if selected_goal == role:
            score += 15

        missing = list(set(data["skills"]) - set(selected_skills))

        results.append({
            "role": role,
            "score": score,
            "missing": missing,
            "stack": data["stack"],
            "roadmap": data["roadmap"]
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    best = results[0]

    top = ctk.CTkFrame(results_area, fg_color=COLOR_CARD, corner_radius=10, border_width=2, border_color=COLOR_CYAN)
    top.pack(fill="x", padx=10, pady=10)

    ctk.CTkLabel(
        top,
        text="🏆 BEST MATCH",
        font=("Arial", 24, "bold"),
        text_color=COLOR_CYAN
    ).pack(pady=(15, 5))

    ctk.CTkLabel(
        top,
        text=best["role"],
        font=("Arial", 30, "bold"),
        text_color=COLOR_TEXT
    ).pack()

    ctk.CTkLabel(
        top,
        text=f"Compatibility Score: {best['score']}%",
        font=("Arial", 18),
        text_color=COLOR_TEXT
    ).pack(pady=5)

    bar = ctk.CTkProgressBar(top, progress_color=COLOR_CYAN, fg_color=COLOR_PANEL)
    bar.pack(fill="x", padx=40, pady=10)
    bar.set(min(best["score"], 100) / 100)

    ctk.CTkLabel(
        top,
        text="🚀 Recommended Tech Stack",
        font=("Arial", 20, "bold"),
        text_color=COLOR_PURPLE
    ).pack(pady=(15, 5))

    for tech in best["stack"]:
        ctk.CTkLabel(
            top,
            text=f"✓  {tech}",
            font=("Arial", 16),
            text_color=COLOR_TEXT
        ).pack(anchor="w", padx=40, pady=2)

    ctk.CTkLabel(
        top,
        text="📚 Learning Roadmap",
        font=("Arial", 20, "bold"),
        text_color=COLOR_PURPLE
    ).pack(pady=(15, 5))

    for step in best["roadmap"]:
        ctk.CTkLabel(
            top,
            text=f"➜  {step}",
            font=("Arial", 16),
            text_color=COLOR_TEXT
        ).pack(anchor="w", padx=40, pady=2)

    if best["missing"]:
        ctk.CTkLabel(
            top,
            text="⚠ Skills To Learn",
            font=("Arial", 20, "bold"),
            text_color=COLOR_ORANGE
        ).pack(pady=(15, 5))

        for skill in best["missing"]:
            ctk.CTkLabel(
                top,
                text=f"• {skill}",
                font=("Arial", 16, "bold"),
                text_color=COLOR_ORANGE
            ).pack(pady=2)

    ctk.CTkLabel(
        results_area,
        text="Other Recommendations",
        font=("Arial", 22, "bold"),
        text_color=COLOR_TEXT
    ).pack(pady=(20, 10))

    for item in results[1:4]:
        card = ctk.CTkFrame(results_area, fg_color=COLOR_CARD, corner_radius=8)
        card.pack(fill="x", padx=10, pady=8)

        ctk.CTkLabel(
            card,
            text=item["role"],
            font=("Arial", 18, "bold"),
            text_color=COLOR_TEXT
        ).pack(anchor="w", padx=20, pady=(10, 2))

        ctk.CTkLabel(
            card,
            text=f"Score: {item['score']}%",
            font=("Arial", 14),
            text_color=COLOR_TEXT
        ).pack(anchor="w", padx=20)

        p = ctk.CTkProgressBar(card, progress_color=COLOR_PURPLE, fg_color=COLOR_PANEL)
        p.pack(fill="x", padx=20, pady=(10, 15))
        p.set(min(item["score"], 100) / 100)

def clear_all():
    for var in skill_vars.values():
        var.set(False)
    goal_menu.set("Any")
    interest_menu.set(interests[0])
    clear_results()

app.mainloop()