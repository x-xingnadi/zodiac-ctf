from flask import Flask, render_template, request, abort

app = Flask(__name__)

STAR_KEY = "arrow-to-the-stars-999"

zodiac_data = {
    "aries": {
        "name": "Aries",
        "symbol": "♈",
        "element": "Fire",
        "planet": "Mars",
        "meaning": "Aries is the first sign of the zodiac, representing courage, action, and new beginnings. This sign carries the energy of someone who starts things with confidence and is not afraid to take risks.",
        "personality": "Aries people are often bold, energetic, and passionate. They like challenges and usually prefer action over waiting. Sometimes they may act too quickly, but their strong spirit helps them move forward even when things are difficult.",
        "strengths": "Brave, confident, active, honest, independent",
        "weaknesses": "Impatient, impulsive, easily frustrated",
        "life_message": "Your power comes from your courage, but your wisdom grows when you learn patience.",
        "image": "aries.jpg"
    },

    "taurus": {
        "name": "Taurus",
        "symbol": "♉",
        "element": "Earth",
        "planet": "Venus",
        "meaning": "Taurus represents stability, comfort, loyalty, and patience. This sign is connected with nature, beauty, material security, and the ability to build something slowly but strongly.",
        "personality": "Taurus people are usually calm, reliable, and practical. They value peace, comfort, and trust. They do not like being rushed and often prefer steady progress. Once they decide something, they can be very determined.",
        "strengths": "Loyal, patient, practical, stable, hardworking",
        "weaknesses": "Stubborn, resistant to change, overly attached to comfort",
        "life_message": "Your strength is your stability, but growth begins when you allow change into your life.",
        "image": "taurus.jpg"
    },

    "gemini": {
        "name": "Gemini",
        "symbol": "♊",
        "element": "Air",
        "planet": "Mercury",
        "meaning": "Gemini represents communication, curiosity, learning, and adaptability. This sign is connected with ideas, conversations, movement, and seeing life from different perspectives.",
        "personality": "Gemini people are often clever, social, and quick-thinking. They enjoy learning new things and sharing ideas. Their mind moves fast, which makes them interesting, but they may sometimes struggle to focus on one thing for a long time.",
        "strengths": "Smart, expressive, adaptable, curious, friendly",
        "weaknesses": "Restless, inconsistent, easily distracted",
        "life_message": "Your mind is your gift, but your growth comes from using your ideas with purpose.",
        "image": "gemini.jpg"
    },

    "cancer": {
        "name": "Cancer",
        "symbol": "♋",
        "element": "Water",
        "planet": "Moon",
        "meaning": "Cancer represents emotion, protection, memory, family, and intuition. This sign is deeply connected with feelings and the need to create a safe emotional space.",
        "personality": "Cancer people are usually caring, sensitive, and protective. They understand emotions deeply and often care strongly for the people they love. They may seem quiet at first, but their inner world is rich and powerful.",
        "strengths": "Caring, loyal, intuitive, protective, emotionally deep",
        "weaknesses": "Moody, overly sensitive, afraid of being hurt",
        "life_message": "Your heart is your strength, but you must protect yourself without closing yourself off from the world.",
        "image": "cancer.jpg"
    },

    "leo": {
        "name": "Leo",
        "symbol": "♌",
        "element": "Fire",
        "planet": "Sun",
        "meaning": "Leo represents confidence, creativity, leadership, pride, and self-expression. This sign carries the energy of the Sun, bringing warmth, visibility, and personal power.",
        "personality": "Leo people are often charismatic, generous, and expressive. They enjoy inspiring others and being appreciated for who they are. They have strong creative energy, but they also need to learn humility and emotional balance.",
        "strengths": "Confident, generous, creative, loyal, inspiring",
        "weaknesses": "Proud, dramatic, attention-seeking",
        "life_message": "Your light can inspire others, but true confidence does not need constant approval.",
        "image": "leo.jpg"
    },

    "virgo": {
        "name": "Virgo",
        "symbol": "♍",
        "element": "Earth",
        "planet": "Mercury",
        "meaning": "Virgo represents analysis, service, improvement, discipline, and practical intelligence. This sign focuses on details, problem-solving, and making life more organized.",
        "personality": "Virgo people are usually thoughtful, careful, and helpful. They notice things that others miss and often want to improve everything around them. Sometimes they may be too hard on themselves, but their dedication makes them dependable.",
        "strengths": "Organized, intelligent, helpful, practical, detail-oriented",
        "weaknesses": "Overthinking, perfectionism, self-criticism",
        "life_message": "Your ability to improve things is powerful, but remember that perfection is not required to be valuable.",
        "image": "virgo.jpg"
    },

    "libra": {
        "name": "Libra",
        "symbol": "♎",
        "element": "Air",
        "planet": "Venus",
        "meaning": "Libra represents balance, harmony, beauty, fairness, and relationships. This sign seeks peace and connection, and often understands both sides of a situation.",
        "personality": "Libra people are often charming, thoughtful, and diplomatic. They value kindness, justice, and emotional balance. They may avoid conflict because they want peace, but they become stronger when they learn to make clear decisions.",
        "strengths": "Fair, charming, peaceful, social, understanding",
        "weaknesses": "Indecisive, conflict-avoidant, people-pleasing",
        "life_message": "Your gift is harmony, but your voice matters too. Peace should not mean losing yourself.",
        "image": "libra.jpg"
    },

    "scorpio": {
        "name": "Scorpio",
        "symbol": "♏",
        "element": "Water",
        "planet": "Pluto",
        "meaning": "Scorpio represents depth, mystery, transformation, power, and emotional truth. This sign is connected with hidden feelings, strong loyalty, and personal rebirth.",
        "personality": "Scorpio people are often intense, loyal, and deeply emotional. They do not trust easily, but when they care, they care strongly. They are good at seeing beneath the surface and understanding what others try to hide.",
        "strengths": "Loyal, powerful, brave, passionate, perceptive",
        "weaknesses": "Secretive, jealous, controlling, emotionally intense",
        "life_message": "Your depth is your power, but healing comes when you learn to trust without fear.",
        "image": "scorpio.jpg"
    },

    "sagittarius": {
        "name": "Sagittarius",
        "symbol": "♐",
        "element": "Fire",
        "planet": "Jupiter",
        "meaning": "Sagittarius represents adventure, truth, freedom, learning, and exploration. This sign is known as the Archer, always aiming toward higher knowledge, distant places, and bigger dreams.",
        "personality": "Sagittarius people are often optimistic, honest, curious, and independent. They love discovering new ideas and experiences. They dislike feeling trapped and often search for meaning in life. Sometimes their honesty can be too direct, but their heart usually seeks truth.",
        "strengths": "Adventurous, honest, optimistic, curious, independent",
        "weaknesses": "Restless, blunt, careless with details",
        "life_message": "Your arrow points toward truth, but wisdom comes when freedom is guided by responsibility.",
        "image": "sagittarius.jpg"
    },

    "capricorn": {
        "name": "Capricorn",
        "symbol": "♑",
        "element": "Earth",
        "planet": "Saturn",
        "meaning": "Capricorn represents ambition, patience, responsibility, discipline, and long-term success. This sign understands that real achievement requires time, effort, and structure.",
        "personality": "Capricorn people are usually hardworking, mature, and goal-focused. They often take life seriously and want to build a secure future. They may hide their emotions, but they care deeply through their actions.",
        "strengths": "Disciplined, responsible, ambitious, patient, reliable",
        "weaknesses": "Too serious, emotionally reserved, work-focused",
        "life_message": "Your discipline can take you far, but success is more meaningful when you also allow joy.",
        "image": "capricorn.jpg"
    },

    "aquarius": {
        "name": "Aquarius",
        "symbol": "♒",
        "element": "Air",
        "planet": "Uranus",
        "meaning": "Aquarius represents originality, innovation, freedom, humanity, and future thinking. This sign is connected with new ideas, social change, and thinking differently from the crowd.",
        "personality": "Aquarius people are often independent, creative, and unique. They may see the world in a different way and enjoy challenging old ideas. Sometimes they seem emotionally distant, but they often care deeply about people and society.",
        "strengths": "Original, intelligent, independent, creative, open-minded",
        "weaknesses": "Detached, stubborn, unpredictable",
        "life_message": "Your uniqueness is your power, but connection with others gives your ideas greater meaning.",
        "image": "aquarius.jpg"
    },

    "pisces": {
        "name": "Pisces",
        "symbol": "♓",
        "element": "Water",
        "planet": "Neptune",
        "meaning": "Pisces represents dreams, compassion, imagination, spirituality, and emotional understanding. This sign is deeply connected with empathy, creativity, and the unseen world.",
        "personality": "Pisces people are often gentle, artistic, emotional, and intuitive. They feel things deeply and may understand others without many words. Their imagination is strong, but they need boundaries so they do not lose themselves in emotions.",
        "strengths": "Compassionate, creative, intuitive, gentle, understanding",
        "weaknesses": "Overly emotional, escapist, easily influenced",
        "life_message": "Your imagination is beautiful, but your dreams become stronger when you stay grounded.",
        "image": "pisces.jpg"
    }
}


@app.route("/")
def index():
    return render_template("index.html", zodiac_data=zodiac_data)


@app.route("/zodiac/<sign>")
def zodiac(sign):
    sign = sign.lower()

    if sign not in zodiac_data:
        abort(404)

    zodiac = zodiac_data[sign]
    return render_template("zodiac.html", zodiac=zodiac, sign=sign)

@app.route("/star-vault")
def star_vault():
    key = request.args.get("key", "")

    if key == STAR_KEY:
        return render_template("star_vault.html")

    return render_template("locked.html"), 403
    
if __name__ == "__main__":
    app.run(debug=True)