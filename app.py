from flask import Flask, render_template, request
import random
import hashlib

app = Flask(__name__)

# ──────────────────────────────────────
#          FUN DATA
# ──────────────────────────────────────

PERSONALITY_TYPES = [
    {"title": "Main Character", "emoji": "👑", "color": "#FFD700"},
    {"title": "Mysterious Villain", "emoji": "🦹", "color": "#8B0000"},
    {"title": "Chaotic Gremlin", "emoji": "😈", "color": "#FF4500"},
    {"title": "Sunshine Human", "emoji": "☀️", "color": "#FFA500"},
    {"title": "NPC Energy", "emoji": "🤖", "color": "#808080"},
    {"title": "Sleepy Genius", "emoji": "😴", "color": "#6A5ACD"},
    {"title": "Snack Enthusiast", "emoji": "🍕", "color": "#FF6347"},
    {"title": "Overthinking Champion", "emoji": "🧠", "color": "#4169E1"},
    {"title": "Accidental Comedian", "emoji": "😂", "color": "#32CD32"},
    {"title": "Future Billionaire", "emoji": "💰", "color": "#228B22"},
    {"title": "Drama Magnet", "emoji": "🎭", "color": "#FF1493"},
    {"title": "Quiet Observer", "emoji": "👀", "color": "#2F4F4F"},
    {"title": "Vibe Controller", "emoji": "🎧", "color": "#9400D3"},
    {"title": "Plot Twist Generator", "emoji": "🌀", "color": "#00CED1"},
    {"title": "Professional Procrastinator", "emoji": "⏰", "color": "#CD853F"},
]

ROASTS = [
    "You look like you Google 'how to be cool' at least once a week.",
    "Your WiFi probably disconnects just to get a break from you.",
    "You give off 'submits assignment 1 minute before deadline' energy.",
    "You're the human version of a participation trophy. But a cute one.",
    "Your search history could be a Netflix comedy special.",
    "You probably name your houseplants and apologize when you forget to water them.",
    "You peaked in a dream once and have been chasing that high ever since.",
    "Your life is basically a meme compilation, and honestly... iconic.",
    "You look like you cry during Disney movies. Respect.",
    "Your vibe is 'I'll start the diet on Monday' every single week.",
    "You have the energy of someone who waves back at someone who wasn't waving at you.",
    "You give 'I rehearse arguments in the shower' energy.",
    "You're the type to say 'I'm not tired' while yawning.",
    "You look like your phone battery is always at 3%.",
    "You radiate 'forgot why I walked into this room' energy.",
]

COMPLIMENTS = [
    "But honestly? The world needs more people like you.",
    "Jokes aside, your energy lights up every room.",
    "Real talk — you're genuinely one of a kind.",
    "But for real, you're cooler than you think.",
    "In all seriousness, you're absolutely legendary.",
    "But don't change — you're perfect chaos.",
    "Honestly though, you're someone people remember.",
    "Real ones know — you're built different.",
    "But let's be honest, everyone wants to be around you.",
    "The truth? You make ordinary moments extraordinary.",
]

MOTTOS = [
    "Sleep is for the weak. But also... naps are life.",
    "Be yourself. Unless you can be a dragon. Then be a dragon.",
    "Work hard. Nap harder.",
    "Life is short. Eat the pizza.",
    "Stay humble. Stay hungry. Stay confused.",
    "Dream big. Start small. Take naps in between.",
    "Be the energy you want to attract. Or just drink coffee.",
    "Not all heroes wear capes. Some wear pajamas all day.",
    "Think outside the box. Then sit in the box because boxes are cozy.",
    "Today's goal: Be less of a mess than yesterday.",
]

SPIRIT_ANIMALS = [
    {"animal": "Cat", "emoji": "🐱", "reason": "Independent, mysterious, sleeps 16 hours a day"},
    {"animal": "Golden Retriever", "emoji": "🐕", "reason": "Loyal, excited about everything, loves snacks"},
    {"animal": "Owl", "emoji": "🦉", "reason": "Wise, night owl, judges everyone silently"},
    {"animal": "Penguin", "emoji": "🐧", "reason": "Cute, awkward walker, thrives in chaos"},
    {"animal": "Fox", "emoji": "🦊", "reason": "Clever, sneaky, always has a plan B"},
    {"animal": "Sloth", "emoji": "🦥", "reason": "Chill energy, no rush, life is a hammock"},
    {"animal": "Dolphin", "emoji": "🐬", "reason": "Smart, social, always showing off"},
    {"animal": "Red Panda", "emoji": "🐾", "reason": "Adorable, underrated, secretly powerful"},
    {"animal": "Wolf", "emoji": "🐺", "reason": "Pack leader, loyal, howls at deadlines"},
    {"animal": "Parrot", "emoji": "🦜", "reason": "Loud, colorful, repeats everything"},
]


def generate_result(name):
    """Generate a consistent result for each name using hashing."""
    # Use hash so same name always gets same result
    name_hash = int(hashlib.md5(name.lower().encode()).hexdigest(), 16)

    personality = PERSONALITY_TYPES[name_hash % len(PERSONALITY_TYPES)]
    roast = ROASTS[name_hash % len(ROASTS)]
    compliment = COMPLIMENTS[name_hash % len(COMPLIMENTS)]
    motto = MOTTOS[name_hash % len(MOTTOS)]
    spirit = SPIRIT_ANIMALS[name_hash % len(SPIRIT_ANIMALS)]
    vibe_score = (name_hash % 41) + 60  # Score between 60-100

    return {
        "name": name,
        "personality": personality,
        "roast": roast,
        "compliment": compliment,
        "motto": motto,
        "spirit": spirit,
        "vibe_score": vibe_score,
    }


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if name:
            result = generate_result(name)
    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)