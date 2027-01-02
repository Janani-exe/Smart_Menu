# 🍲 Smart Kitchen Menu (`v1.0.02`)

**Smart Kitchen Menu** is a warm, mobile-first, zero-build-step Indian kitchen meal planner that helps mothers and beginner cooks skip daily *"what should I cook?"* decision fatigue by turning available vegetables and dals into personalized regional meals.

---

## ✨ Core Features

1. **First-Visit Onboarding & Profile Persistence**
   - Clean welcome screen to create a profile or log back into saved profiles (`localStorage` mock DB isolated behind `ApiAdapter` for an easy FastAPI + SQLite upgrade).
   - **6 Regional Cuisines**: Tamil Nadu, Andhra/Telangana, Karnataka, Kerala, Maharashtra, and North India.
   - **Searchable Favorite Dishes Multi-Select**: Pick your family's regular favorites once; they are automatically prioritized in daily recommendations.

2. **Full 5-Language Localization (`i18n`)**
   - Instant live switching between **English**, **Tamil (தமிழ்)**, **Telugu (తెలుగు)**, **Kannada (ಕನ್ನಡ)**, and **Hindi (हिन्दी)**.
   - Translates *every* UI element—headers, buttons, nav tabs, 18 vegetables, 9 dals/legumes, dish titles, descriptions, pantry staples, and every numbered cooking step.

3. **Tap-First Kitchen Check-In**
   - Visual emoji chips for **Veggies** and **Dals** with **Common Staples** and **Clear** shortcuts.
   - Inline **`+ Add`** input for custom vegetables and dals, remembered per user across sessions.
   - **`Missing 1 Ingredient`** filter toggle with live badge count and missing-item callouts.

4. **32 Authentic Regional Recipes & Smart Matching**
   - Balanced across **Breakfast**, **Lunch**, and **Dinner** (e.g., *Vegetable Sambar*, *Pepper Garlic Rasam*, *Kara Kuzhambu*, *Bele Saaru*, *Pesarattu*, *Kanda Batata Poha*, *Avial*, *Dal Tadka*, *Aloo Paratha*, *Rajma Masala*).
   - Displays prep time, region tag, **Ingredient Match %** bar, **Favorite** & **Today's Pick** badges, and **Shuffle Pick**.

5. **Distraction-Free "Cook This" Mode**
   - Large, counter-friendly step-by-step vertical checklist with a live `<progress>` bar.
   - Collapsible **Ingredients Checklist** (*ready / missing / staples*).
   - Optional **per-step countdown timers** (Start / Pause / Resume / Reset) with a gentle Web Audio kitchen bell on completion.

6. **Saved Menus & 7-Day Weekly Planner**
   - Bookmark daily Breakfast/Lunch/Dinner combos and re-apply them to Today in one tap.
   - Responsive **Mon–Sun Weekly Meal Planner** grid with click-to-cook slots.

---

## 🛠️ Tech Stack

- **Frontend**: Self-contained `index.html` (Semantic HTML5, Vanilla CSS with `#FFFAF5` cream & `#D97706` saffron/terracotta design tokens, Vanilla ES6+ JavaScript, View Transitions API, native `<dialog>` modals, Web Audio API)
- **Typography**: `Fraunces`, `Plus Jakarta Sans`, and `Noto Sans` Indic fallbacks (`Tamil`, `Telugu`, `Kannada`, `Devanagari`)
- **Backend-Ready Architecture**: `ApiAdapter` in `index.html` mirrors FastAPI + SQLite + Pydantic schemas (`users`, `recipes`, `user_pantry`, `saved_menus`, `weekly_plan`). Includes the original `app.py` Flask starter prototype for reference.

---

## 🚀 Quick Start

No build step or package installation required:

1. **Open `index.html`** directly in any modern browser (Chrome, Edge, Firefox, Safari), **or** serve it locally:
   ```bash
   python3 -m http.server 4173
   ```
   Then open `http://localhost:4173`.
2. Create your profile, choose your language, state/cuisine, and family favorites.
3. Tap the vegetables and dals in your kitchen and click **Generate Today's Menu**.

---

## 🧪 Verification

```bash
# Validate JS syntax, 32 recipes, 27 ingredients, and 5-language i18n keys
python3 scripts/verify_app.py
```

---

## 📜 Version History

- **`v1.0.02`** — Self-contained v2 upgrade with full 5-language i18n, 32 regional recipes, searchable favorites, Cook This mode with step timers, Saved Menus, and 7-day Weekly Planner.
- **`Verison_1`** — Initial Flask (`app.py`) + HTML prototype.
