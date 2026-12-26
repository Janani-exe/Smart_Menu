from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Starter regional database (expand this or move to SQLite/Supabase)
RECIPES = [
    {
        "id": 1,
        "name": "Karnataka Bele Saaru (Toor Dal Rasam)",
        "state": "Karnataka",
        "meal_type": "Lunch",
        "veggies": ["tomato", "onion"],
        "dals": ["toor dal"],
        "prep_time": "25 mins",
        "steps": [
            "Pressure cook 1/2 cup toor dal with 1 chopped tomato and a pinch of turmeric for 3 whistles.",
            "Heat 1 tsp oil/ghee in a pan. Add mustard seeds, curry leaves, and chopped onion.",
            "Sauté until onions turn soft, then add the mashed dal and 1 cup water.",
            "Add 1.5 tsp sambar/rasam powder and salt to taste. Simmer for 5–7 minutes.",
            "Garnish with fresh coriander and serve hot with steamed rice."
        ]
    },
    {
        "id": 2,
        "name": "Aloo Beans Palya",
        "state": "Karnataka",
        "meal_type": "Lunch",
        "veggies": ["potato", "beans", "onion"],
        "dals": [],
        "prep_time": "20 mins",
        "steps": [
            "Wash and finely chop potatoes and green beans into small cubes.",
            "Heat oil in a kadhai, temper mustard seeds, urad dal, and curry leaves.",
            "Add chopped onion and sauté for 2 minutes until translucent.",
            "Add potatoes, beans, salt, and turmeric. Cover and cook on low heat for 10–12 minutes.",
            "Sprinkle grated coconut (optional), mix well, and turn off the heat."
        ]
    },
    {
        "id": 3,
        "name": "Dal Tadka",
        "state": "North India",
        "meal_type": "Dinner",
        "veggies": ["tomato", "onion"],
        "dals": ["toor dal", "moong dal"],
        "prep_time": "25 mins",
        "steps": [
            "Rinse 1/2 cup dal and pressure cook with 1.5 cups water, salt, and turmeric for 3 whistles.",
            "In a small pan, heat 1 tbsp ghee. Add cumin seeds (jeera) and let them splutter.",
            "Add finely chopped onion and sauté until golden brown.",
            "Add chopped tomato, red chilli powder, and cook until soft and mushy.",
            "Pour this tempering (tadka) over the cooked dal and simmer for 3 minutes."
        ]
    },
    {
        "id": 4,
        "name": "Tomato Poha / Avalakki",
        "state": "Maharashtra",
        "meal_type": "Breakfast",
        "veggies": ["onion", "tomato", "potato"],
        "dals": [],
        "prep_time": "15 mins",
        "steps": [
            "Rinse 1 cup flattened rice (poha) in a colander and let it drain for 5 minutes.",
            "Heat oil in a pan. Add mustard seeds, cumin, and peanuts (optional).",
            "Add chopped onion and diced potato; cook until potatoes are tender.",
            "Add turmeric, salt, and the softened poha. Toss gently on low heat for 3 minutes.",
            "Finish with fresh lemon juice and coriander leaves."
        ]
    },
    {
        "id": 5,
        "name": "Sambar (Tamil Style)",
        "state": "Tamil Nadu",
        "meal_type": "Lunch",
        "veggies": ["carrot", "tomato", "onion", "potato"],
        "dals": ["toor dal"],
        "prep_time": "30 mins",
        "steps": [
            "Pressure cook 1/2 cup toor dal with turmeric until soft and mash well.",
            "In a pot, boil chopped veggies with a little water and salt until tender.",
            "Add tamarind extract and 2 tsp sambar powder; boil for 5 minutes until raw smell goes.",
            "Pour in the mashed dal and simmer for another 5 minutes.",
            "Temper with mustard seeds, fenugreek, curry leaves, and dry red chilli in oil."
        ]
    }
]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate-menu", methods=["POST"])
def generate_menu():
    data = request.get_json()
    state = data.get("state", "Karnataka")
    user_veggies = set(v.lower() for v in data.get("veggies", []))
    user_dals = set(d.lower() for d in data.get("dals", []))
    regular_foods = [f.lower() for f in data.get("regular_foods", [])]

    scored_recipes = []
    for recipe in RECIPES:
        req_veggies = set(recipe["veggies"])
        req_dals = set(recipe["dals"])
        all_req = req_veggies | req_dals

        matched_items = (user_veggies & req_veggies) | (user_dals & req_dals)
        match_ratio = (len(matched_items) / len(all_req)) if all_req else 0

        # Scoring formula: Ingredient match + State bonus + Regular food preference
        score = match_ratio * 60
        if recipe["state"].lower() == state.lower():
            score += 25
        if any(rf in recipe["name"].lower() for rf in regular_foods):
            score += 15

        if match_ratio > 0 or recipe["state"].lower() == state.lower():
            scored_recipes.append({
                **recipe,
                "match_percent": int(match_ratio * 100),
                "matched_count": len(matched_items),
                "total_req": len(all_req),
                "score": round(score, 1)
            })

    scored_recipes.sort(key=lambda x: x["score"], reverse=True)
    return jsonify({"menu": scored_recipes})

if __name__ == "__main__":
    app.run(debug=True)