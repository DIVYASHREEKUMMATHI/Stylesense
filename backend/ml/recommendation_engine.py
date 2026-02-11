import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import json
import random

OUTFIT_DATABASE = {
    "casual": {
        "male": [
            {"name": "Classic Denim & Tee", "items": ["Fitted crew-neck t-shirt", "Slim-fit dark wash jeans", "White sneakers"], "colors": ["Navy", "White", "Indigo"]},
            {"name": "Smart Casual Polo", "items": ["Polo shirt", "Chinos", "Loafers"], "colors": ["Olive", "Khaki", "Brown"]},
            {"name": "Weekend Relaxed", "items": ["Henley shirt", "Jogger pants", "Canvas shoes"], "colors": ["Gray", "Black", "White"]},
            {"name": "Layered Casual", "items": ["Button-down shirt", "Light jacket", "Dark jeans", "Boots"], "colors": ["Blue", "Tan", "Denim"]},
        ],
        "female": [
            {"name": "Effortless Chic", "items": ["Flowy blouse", "High-waisted jeans", "Ballet flats"], "colors": ["Blush", "Light Blue", "White"]},
            {"name": "Casual Sundress", "items": ["A-line sundress", "Sandals", "Crossbody bag"], "colors": ["Yellow", "Coral", "Beige"]},
            {"name": "Athleisure Style", "items": ["Crop top", "Leggings", "Platform sneakers"], "colors": ["Black", "Rose", "White"]},
            {"name": "Boho Casual", "items": ["Oversized sweater", "Midi skirt", "Ankle boots"], "colors": ["Rust", "Cream", "Olive"]},
        ],
    },
    "office": {
        "male": [
            {"name": "Corporate Classic", "items": ["Tailored blazer", "Dress shirt", "Trousers", "Oxford shoes"], "colors": ["Charcoal", "White", "Navy"]},
            {"name": "Business Casual", "items": ["Sport coat", "Button-down shirt", "Chinos", "Loafers"], "colors": ["Blue", "Light Blue", "Tan"]},
            {"name": "Modern Professional", "items": ["Slim-fit suit", "Tie", "Dress shoes"], "colors": ["Navy", "Burgundy", "Black"]},
        ],
        "female": [
            {"name": "Power Suit", "items": ["Tailored blazer", "Straight-leg trousers", "Pointed-toe pumps"], "colors": ["Black", "White", "Red"]},
            {"name": "Elegant Office", "items": ["Silk blouse", "Pencil skirt", "Kitten heels"], "colors": ["Navy", "Cream", "Blush"]},
            {"name": "Smart Business", "items": ["Structured dress", "Cardigan", "Block heels"], "colors": ["Gray", "Burgundy", "Beige"]},
        ],
    },
    "party": {
        "male": [
            {"name": "Night Out Sharp", "items": ["Slim-fit blazer", "Black shirt", "Dress pants", "Chelsea boots"], "colors": ["Black", "Dark Gray", "Silver"]},
            {"name": "Cocktail Ready", "items": ["Velvet blazer", "Silk shirt", "Tailored trousers", "Dress shoes"], "colors": ["Burgundy", "Black", "Gold"]},
        ],
        "female": [
            {"name": "Glamorous Evening", "items": ["Sequin dress", "Strappy heels", "Clutch"], "colors": ["Gold", "Black", "Silver"]},
            {"name": "Chic Party Look", "items": ["Off-shoulder top", "Leather skirt", "Stilettos"], "colors": ["Red", "Black", "Metallic"]},
            {"name": "Cocktail Elegance", "items": ["Wrap dress", "Statement earrings", "Heeled sandals"], "colors": ["Emerald", "Gold", "Black"]},
        ],
    },
    "festival": {
        "male": [
            {"name": "Festival Vibes", "items": ["Printed shirt", "Shorts", "Sandals", "Sunglasses"], "colors": ["Tropical Print", "Khaki", "Brown"]},
            {"name": "Cultural Celebration", "items": ["Kurta", "Pajama", "Mojari shoes"], "colors": ["Saffron", "White", "Gold"]},
        ],
        "female": [
            {"name": "Festival Queen", "items": ["Embroidered kurti", "Palazzo pants", "Juttis", "Statement jewelry"], "colors": ["Magenta", "Gold", "Teal"]},
            {"name": "Bohemian Festival", "items": ["Maxi dress", "Layered necklaces", "Gladiator sandals"], "colors": ["Mustard", "Turquoise", "Coral"]},
        ],
    },
    "wedding": {
        "male": [
            {"name": "Wedding Formal", "items": ["Three-piece suit", "Silk tie", "Pocket square", "Oxford shoes"], "colors": ["Navy", "Silver", "White"]},
            {"name": "Traditional Groom", "items": ["Sherwani", "Churidar", "Mojari", "Pagdi"], "colors": ["Ivory", "Gold", "Maroon"]},
        ],
        "female": [
            {"name": "Wedding Guest Glam", "items": ["Floor-length gown", "Statement necklace", "Clutch", "Heels"], "colors": ["Emerald", "Gold", "Champagne"]},
            {"name": "Traditional Elegance", "items": ["Lehenga", "Dupatta", "Kundan jewelry", "Embroidered heels"], "colors": ["Red", "Gold", "Magenta"]},
        ],
    },
}

ACCESSORIES_DB = {
    "casual": {"male": ["Leather watch", "Sunglasses", "Canvas belt", "Beanie"], "female": ["Stud earrings", "Tote bag", "Scarf", "Sunglasses"]},
    "office": {"male": ["Leather briefcase", "Cufflinks", "Dress watch", "Leather belt"], "female": ["Pearl earrings", "Structured handbag", "Silk scarf", "Watch"]},
    "party": {"male": ["Statement watch", "Pocket square", "Tie clip", "Leather bracelet"], "female": ["Statement earrings", "Clutch", "Cocktail ring", "Hair accessories"]},
    "festival": {"male": ["Beaded bracelet", "Stole", "Traditional shoes", "Brooch"], "female": ["Bangles", "Maang tikka", "Anklet", "Jhumka earrings"]},
    "wedding": {"male": ["Cufflinks", "Boutonniere", "Pocket watch", "Brooch"], "female": ["Statement necklace", "Embellished clutch", "Chandelier earrings", "Hair comb"]},
}

SKIN_TONE_COLORS = {
    "fair": {"best": ["Pastels", "Jewel Tones", "Soft Pink", "Lavender", "Light Blue"], "avoid": ["Neon Yellow", "Washed-out Beige"]},
    "light": {"best": ["Rose", "Peach", "Teal", "Emerald", "Berry"], "avoid": ["Orange", "Bright Yellow"]},
    "medium": {"best": ["Earth Tones", "Olive", "Rust", "Coral", "Turquoise"], "avoid": ["Pale Yellow", "Light Beige"]},
    "olive": {"best": ["Burgundy", "Burnt Orange", "Mustard", "Deep Purple", "Teal"], "avoid": ["Neon Green", "Silver Gray"]},
    "tan": {"best": ["White", "Off-white", "Bright Colors", "Cobalt Blue", "Fuchsia"], "avoid": ["Brown", "Dark Khaki"]},
    "dark": {"best": ["Bold Colors", "Royal Blue", "Bright Red", "Emerald Green", "Gold"], "avoid": ["Dark Brown", "Navy"]},
}

WEATHER_SUGGESTIONS = {
    "hot": {"layers": "Light and breathable fabrics", "fabrics": ["Cotton", "Linen", "Chambray"], "tips": "Opt for loose-fitting garments, light colors, and UV-protective accessories."},
    "warm": {"layers": "Single comfortable layer", "fabrics": ["Cotton", "Light Denim", "Rayon"], "tips": "Go for versatile pieces that work indoors and outdoors."},
    "mild": {"layers": "Light layering recommended", "fabrics": ["Cotton Blend", "Light Wool", "Denim"], "tips": "A light jacket or cardigan adds style and warmth for cooler moments."},
    "cool": {"layers": "Medium layering", "fabrics": ["Wool", "Cashmere", "Corduroy"], "tips": "Layer with sweaters, cardigans, and structured jackets."},
    "cold": {"layers": "Heavy layering essential", "fabrics": ["Wool", "Fleece", "Down", "Leather"], "tips": "Invest in a quality coat, warm accessories like scarves and gloves."},
}

BUDGET_FILTERS = {
    "low": {"range": "$0-$50", "tip": "Look for sales, thrift stores, and mix-and-match basics. Prioritize versatile pieces."},
    "medium": {"range": "$50-$150", "tip": "Invest in key pieces and accessorize smartly. Mid-range brands offer great quality."},
    "high": {"range": "$150-$500", "tip": "Focus on quality fabrics and tailored fits. Consider designer collaborations."},
    "luxury": {"range": "$500+", "tip": "Invest in timeless designer pieces, bespoke tailoring, and premium accessories."},
}

BODY_TYPE_TIPS = {
    "slim": "Layering adds dimension. Try textured fabrics, horizontal patterns, and structured jackets to create visual volume.",
    "athletic": "Showcase your physique with well-fitted clothing. Slim-fit shirts and tapered pants work well. Avoid overly baggy clothes.",
    "average": "Most styles work well on you. Experiment freely with different cuts and silhouettes. Focus on proper fit.",
    "curvy": "Embrace your curves with wrap dresses, high-waisted pants, and A-line skirts. Structured pieces create a polished look.",
    "plus_size": "V-necklines, vertical patterns, and monochrome outfits elongate the silhouette. Well-fitted pieces are key—avoid too-tight or too-loose.",
}


class FashionRecommendationEngine:
    def __init__(self):
        self.model = RandomForestClassifier(n_estimators=50, random_state=42)
        self.label_encoders = {}
        self._train_model()

    def _train_model(self):
        features_list = []
        labels = []

        genders = ["male", "female"]
        age_groups = ["18-25", "26-35", "36-45", "46+"]
        skin_tones = list(SKIN_TONE_COLORS.keys())
        body_types = list(BODY_TYPE_TIPS.keys())
        occasions = list(OUTFIT_DATABASE.keys())

        for encoder_name, values in [("gender", genders), ("age_group", age_groups),
                                      ("skin_tone", skin_tones), ("body_type", body_types),
                                      ("occasion", occasions)]:
            le = LabelEncoder()
            le.fit(values)
            self.label_encoders[encoder_name] = le

        np.random.seed(42)
        for _ in range(500):
            gender = np.random.choice(genders)
            age = np.random.choice(age_groups)
            skin = np.random.choice(skin_tones)
            body = np.random.choice(body_types)
            occasion = np.random.choice(occasions)

            features_list.append([
                self.label_encoders["gender"].transform([gender])[0],
                self.label_encoders["age_group"].transform([age])[0],
                self.label_encoders["skin_tone"].transform([skin])[0],
                self.label_encoders["body_type"].transform([body])[0],
                self.label_encoders["occasion"].transform([occasion])[0],
            ])

            style_score = (
                self.label_encoders["occasion"].transform([occasion])[0] * 2 +
                self.label_encoders["age_group"].transform([age])[0] +
                self.label_encoders["body_type"].transform([body])[0]
            )
            labels.append(min(style_score % 4, 3))

        X = np.array(features_list)
        y = np.array(labels)
        self.model.fit(X, y)

    def get_recommendation(self, gender, age_group, skin_tone, body_type, occasion, budget="medium", weather="mild"):
        gender_lower = gender.lower()
        occasion_lower = occasion.lower()
        skin_lower = skin_tone.lower()
        body_lower = body_type.lower()
        budget_lower = budget.lower() if budget else "medium"
        weather_lower = weather.lower() if weather else "mild"

        features = np.array([[
            self.label_encoders["gender"].transform([gender_lower])[0],
            self.label_encoders["age_group"].transform([age_group])[0],
            self.label_encoders["skin_tone"].transform([skin_lower])[0],
            self.label_encoders["body_type"].transform([body_lower])[0],
            self.label_encoders["occasion"].transform([occasion_lower])[0],
        ]])

        style_index = self.model.predict(features)[0]
        confidence = max(self.model.predict_proba(features)[0]) * 100

        occasion_outfits = OUTFIT_DATABASE.get(occasion_lower, OUTFIT_DATABASE["casual"])
        gender_outfits = occasion_outfits.get(gender_lower, occasion_outfits.get("male", []))

        selected_outfits = gender_outfits if len(gender_outfits) <= 3 else random.sample(gender_outfits, min(3, len(gender_outfits)))

        accessories = ACCESSORIES_DB.get(occasion_lower, ACCESSORIES_DB["casual"]).get(gender_lower, [])
        skin_colors = SKIN_TONE_COLORS.get(skin_lower, SKIN_TONE_COLORS["medium"])
        body_tip = BODY_TYPE_TIPS.get(body_lower, BODY_TYPE_TIPS["average"])
        weather_info = WEATHER_SUGGESTIONS.get(weather_lower, WEATHER_SUGGESTIONS["mild"])
        budget_info = BUDGET_FILTERS.get(budget_lower, BUDGET_FILTERS["medium"])

        outfit_descriptions = []
        for outfit in selected_outfits:
            desc = self._generate_outfit_description(outfit, occasion_lower, gender_lower, skin_lower, body_lower)
            outfit_descriptions.append(desc)

        styling_tips = self._generate_styling_tips(gender_lower, age_group, skin_lower, body_lower, occasion_lower, weather_lower)

        return {
            "outfits": selected_outfits,
            "color_recommendations": {
                "best_colors": skin_colors["best"],
                "avoid_colors": skin_colors["avoid"],
            },
            "accessories": accessories,
            "outfit_descriptions": outfit_descriptions,
            "styling_tips": styling_tips,
            "body_type_advice": body_tip,
            "weather_suggestion": weather_info,
            "budget_info": budget_info,
            "confidence_score": round(confidence, 1),
            "style_profile": self._get_style_profile(style_index),
        }

    def _generate_outfit_description(self, outfit, occasion, gender, skin_tone, body_type):
        name = outfit["name"]
        items = ", ".join(outfit["items"])
        colors = ", ".join(outfit["colors"])

        templates = [
            f"The '{name}' look is perfect for a {occasion} setting. Combine {items} in {colors} tones for a polished appearance. This ensemble complements {skin_tone} skin beautifully and works great for a {body_type} body type.",
            f"Elevate your {occasion} style with the '{name}' ensemble. Featuring {items}, this outfit in {colors} creates a harmonious look that flatters {skin_tone} complexions and enhances a {body_type} frame.",
            f"For your next {occasion} event, try the '{name}' combination: {items}. The {colors} palette is specifically chosen to complement {skin_tone} skin tones. This style is ideal for {body_type} builds.",
        ]
        return random.choice(templates)

    def _generate_styling_tips(self, gender, age_group, skin_tone, body_type, occasion, weather):
        tips = []

        tips.append(f"For {skin_tone} skin, the most flattering colors are {', '.join(SKIN_TONE_COLORS.get(skin_tone, SKIN_TONE_COLORS['medium'])['best'][:3])}.")
        tips.append(BODY_TYPE_TIPS.get(body_type, BODY_TYPE_TIPS["average"]))

        weather_data = WEATHER_SUGGESTIONS.get(weather, WEATHER_SUGGESTIONS["mild"])
        tips.append(f"Weather tip: {weather_data['tips']}")
        tips.append(f"Recommended fabrics for current weather: {', '.join(weather_data['fabrics'])}.")

        if age_group == "18-25":
            tips.append("At your age, experiment with bold patterns and trendy accessories. Don't be afraid to mix styles!")
        elif age_group == "26-35":
            tips.append("Build a versatile wardrobe with investment pieces. Quality over quantity creates lasting style.")
        elif age_group == "36-45":
            tips.append("Refined elegance works best. Focus on tailored fits and classic pieces with modern touches.")
        else:
            tips.append("Timeless classics never go out of style. Invest in well-made pieces with sophisticated details.")

        if occasion == "office":
            tips.append("Keep accessories minimal and professional. A quality watch and subtle jewelry make a statement.")
        elif occasion == "party":
            tips.append("This is your moment to shine! Add statement pieces and don't shy away from bold choices.")
        elif occasion == "wedding":
            tips.append("Respect the dress code. Avoid white (unless you're the bride!) and opt for elegant, festive colors.")

        return tips

    def _get_style_profile(self, index):
        profiles = [
            {"name": "Classic Elegance", "description": "You gravitate toward timeless, refined pieces that never go out of style."},
            {"name": "Modern Trendsetter", "description": "You love staying ahead of trends and aren't afraid to experiment with bold choices."},
            {"name": "Minimalist Chic", "description": "Less is more for you. Clean lines, neutral palettes, and quality basics define your style."},
            {"name": "Eclectic Creative", "description": "You mix and match with confidence, creating unique looks that express your personality."},
        ]
        return profiles[int(index) % len(profiles)]

    def get_trending(self):
        trending = [
            {"name": "Quiet Luxury", "description": "Understated elegance with premium fabrics and minimal branding", "season": "All Year", "category": "Trend"},
            {"name": "Dopamine Dressing", "description": "Bold, vibrant colors that boost your mood and confidence", "season": "Spring/Summer", "category": "Trend"},
            {"name": "Neo-Preppy", "description": "Classic preppy style with a modern, inclusive twist", "season": "Fall/Winter", "category": "Trend"},
            {"name": "Coastal Grandmother", "description": "Relaxed, elegant beach-inspired aesthetics with linen and neutrals", "season": "Summer", "category": "Trend"},
            {"name": "Dark Academia", "description": "Scholarly elegance with tweed, plaid, and earth tones", "season": "Fall/Winter", "category": "Trend"},
            {"name": "Barbiecore", "description": "Bold pinks and playful femininity across all gender expressions", "season": "Spring/Summer", "category": "Trend"},
            {"name": "Gorpcore", "description": "Outdoor-inspired fashion meets urban streetwear", "season": "All Year", "category": "Trend"},
            {"name": "Regencycore", "description": "Romantic, historical-inspired fashion with corsets and flowing fabrics", "season": "Spring", "category": "Trend"},
        ]
        return trending


recommendation_engine = FashionRecommendationEngine()
