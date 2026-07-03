"""
Static content bank for Gyanmitra.
Three worlds (levels), each mapped to an age group, each holding topics,
each topic holding easy/medium/hard question sets.

Question shape:
{
  "id": str,
  "prompt": str,           # spoken aloud (TTS) and shown as text
  "visual": str,           # single emoji used as the big on-screen icon
  "options": [ {"label": str, "emoji": str}, ... ],
  "answer": int,           # index into options
  "points": int
}
"""

WORLDS = {
    "sprout": {
        "id": "sprout",
        "name": "Sprout Meadow",
        "level": 1,
        "age_range": "3-5",
        "tagline": "Colours, sounds and shapes for little explorers",
        "mascot_line": "Hi! I'm Miko. Tap the picture that matches what I say!",
        "topics": ["colors_shapes", "animal_sounds"],
    },
    "jungle": {
        "id": "jungle",
        "name": "Jungle Explorers",
        "level": 2,
        "age_range": "6-9",
        "tagline": "Numbers, words and first science discoveries",
        "mascot_line": "Ready for an adventure? Let's solve some puzzles together!",
        "topics": ["math_facts", "reading_words"],
    },
    "galaxy": {
        "id": "galaxy",
        "name": "Galaxy Academy",
        "level": 3,
        "age_range": "10-12",
        "tagline": "Bigger challenges in math, science and thinking skills",
        "mascot_line": "Welcome, cadet. Let's push your brain a little further today.",
        "topics": ["math_challenge", "science_explorer"],
    },
}

TOPIC_LABELS = {
    "colors_shapes": "Colours & Shapes",
    "animal_sounds": "Animals & Sounds",
    "math_facts": "Math Facts",
    "reading_words": "Reading & Words",
    "math_challenge": "Math Challenge",
    "science_explorer": "Science Explorer",
}

QUESTIONS = {
    "colors_shapes": {
        "easy": [
            {"id": "cs-e1", "prompt": "Which one is a RED apple?", "visual": "🍎",
             "options": [{"label": "Red apple", "emoji": "🍎"}, {"label": "Blue car", "emoji": "🚙"}, {"label": "Green leaf", "emoji": "🍃"}],
             "answer": 0, "points": 5},
            {"id": "cs-e2", "prompt": "Find the CIRCLE.", "visual": "⭕",
             "options": [{"label": "Square", "emoji": "🟥"}, {"label": "Circle", "emoji": "⭕"}, {"label": "Triangle", "emoji": "🔺"}],
             "answer": 1, "points": 5},
            {"id": "cs-e3", "prompt": "Which fruit is YELLOW?", "visual": "🍌",
             "options": [{"label": "Grapes", "emoji": "🍇"}, {"label": "Banana", "emoji": "🍌"}, {"label": "Cherry", "emoji": "🍒"}],
             "answer": 1, "points": 5},
        ],
        "medium": [
            {"id": "cs-m1", "prompt": "Which shape has 3 sides?", "visual": "🔺",
             "options": [{"label": "Triangle", "emoji": "🔺"}, {"label": "Circle", "emoji": "⭕"}, {"label": "Star", "emoji": "⭐"}],
             "answer": 0, "points": 8},
            {"id": "cs-m2", "prompt": "Find the thing that is GREEN and grows on trees.", "visual": "🍃",
             "options": [{"label": "Leaf", "emoji": "🍃"}, {"label": "Sun", "emoji": "☀️"}, {"label": "Cloud", "emoji": "☁️"}],
             "answer": 0, "points": 8},
            {"id": "cs-m3", "prompt": "Which one is a SQUARE?", "visual": "🟥",
             "options": [{"label": "Square", "emoji": "🟥"}, {"label": "Heart", "emoji": "❤️"}, {"label": "Star", "emoji": "⭐"}],
             "answer": 0, "points": 8},
        ],
        "hard": [
            {"id": "cs-h1", "prompt": "Which shape has NO corners at all?", "visual": "⭕",
             "options": [{"label": "Triangle", "emoji": "🔺"}, {"label": "Square", "emoji": "🟥"}, {"label": "Circle", "emoji": "⭕"}],
             "answer": 2, "points": 12},
            {"id": "cs-h2", "prompt": "Which two things are the SAME colour?", "visual": "🍅",
             "options": [{"label": "Apple & Tomato", "emoji": "🍎🍅"}, {"label": "Banana & Grapes", "emoji": "🍌🍇"}, {"label": "Leaf & Sun", "emoji": "🍃☀️"}],
             "answer": 0, "points": 12},
            {"id": "cs-h3", "prompt": "Which shape looks like a slice of pizza?", "visual": "🔺",
             "options": [{"label": "Triangle", "emoji": "🔺"}, {"label": "Circle", "emoji": "⭕"}, {"label": "Square", "emoji": "🟥"}],
             "answer": 0, "points": 12},
        ],
    },
    "animal_sounds": {
        "easy": [
            {"id": "as-e1", "prompt": "Which animal says MOO?", "visual": "🐄",
             "options": [{"label": "Cow", "emoji": "🐄"}, {"label": "Dog", "emoji": "🐕"}, {"label": "Cat", "emoji": "🐈"}],
             "answer": 0, "points": 5},
            {"id": "as-e2", "prompt": "Which animal says WOOF?", "visual": "🐕",
             "options": [{"label": "Dog", "emoji": "🐕"}, {"label": "Duck", "emoji": "🦆"}, {"label": "Sheep", "emoji": "🐑"}],
             "answer": 0, "points": 5},
            {"id": "as-e3", "prompt": "Which one lives in water?", "visual": "🐟",
             "options": [{"label": "Fish", "emoji": "🐟"}, {"label": "Lion", "emoji": "🦁"}, {"label": "Bird", "emoji": "🐦"}],
             "answer": 0, "points": 5},
        ],
        "medium": [
            {"id": "as-m1", "prompt": "Which animal is the KING of the jungle?", "visual": "🦁",
             "options": [{"label": "Lion", "emoji": "🦁"}, {"label": "Rabbit", "emoji": "🐇"}, {"label": "Mouse", "emoji": "🐁"}],
             "answer": 0, "points": 8},
            {"id": "as-m2", "prompt": "Which animal can FLY?", "visual": "🦜",
             "options": [{"label": "Parrot", "emoji": "🦜"}, {"label": "Elephant", "emoji": "🐘"}, {"label": "Turtle", "emoji": "🐢"}],
             "answer": 0, "points": 8},
            {"id": "as-m3", "prompt": "Which animal gives us MILK?", "visual": "🐄",
             "options": [{"label": "Cow", "emoji": "🐄"}, {"label": "Tiger", "emoji": "🐅"}, {"label": "Snake", "emoji": "🐍"}],
             "answer": 0, "points": 8},
        ],
        "hard": [
            {"id": "as-h1", "prompt": "Which animal is the TALLEST?", "visual": "🦒",
             "options": [{"label": "Giraffe", "emoji": "🦒"}, {"label": "Dog", "emoji": "🐕"}, {"label": "Cat", "emoji": "🐈"}],
             "answer": 0, "points": 12},
            {"id": "as-h2", "prompt": "Which animal sleeps upside down?", "visual": "🦇",
             "options": [{"label": "Bat", "emoji": "🦇"}, {"label": "Horse", "emoji": "🐴"}, {"label": "Pig", "emoji": "🐖"}],
             "answer": 0, "points": 12},
            {"id": "as-h3", "prompt": "Which of these is a baby dog called?", "visual": "🐕",
             "options": [{"label": "Puppy", "emoji": "🐕"}, {"label": "Kitten", "emoji": "🐈"}, {"label": "Cub", "emoji": "🦁"}],
             "answer": 0, "points": 12},
        ],
    },
    "math_facts": {
        "easy": [
            {"id": "mf-e1", "prompt": "What is 2 + 3?", "visual": "➕", "options": [{"label": "4"}, {"label": "5"}, {"label": "6"}], "answer": 1, "points": 6},
            {"id": "mf-e2", "prompt": "What is 5 - 2?", "visual": "➖", "options": [{"label": "2"}, {"label": "3"}, {"label": "4"}], "answer": 1, "points": 6},
            {"id": "mf-e3", "prompt": "Which number comes after 7?", "visual": "🔢", "options": [{"label": "6"}, {"label": "8"}, {"label": "9"}], "answer": 1, "points": 6},
        ],
        "medium": [
            {"id": "mf-m1", "prompt": "What is 8 + 6?", "visual": "➕", "options": [{"label": "13"}, {"label": "14"}, {"label": "15"}], "answer": 1, "points": 10},
            {"id": "mf-m2", "prompt": "What is 4 x 3?", "visual": "✖️", "options": [{"label": "10"}, {"label": "12"}, {"label": "14"}], "answer": 1, "points": 10},
            {"id": "mf-m3", "prompt": "What is 15 - 7?", "visual": "➖", "options": [{"label": "7"}, {"label": "8"}, {"label": "9"}], "answer": 1, "points": 10},
        ],
        "hard": [
            {"id": "mf-h1", "prompt": "What is 9 x 7?", "visual": "✖️", "options": [{"label": "56"}, {"label": "63"}, {"label": "72"}], "answer": 1, "points": 15},
            {"id": "mf-h2", "prompt": "What is 144 ÷ 12?", "visual": "➗", "options": [{"label": "10"}, {"label": "12"}, {"label": "14"}], "answer": 1, "points": 15},
            {"id": "mf-h3", "prompt": "What is half of 50?", "visual": "🔢", "options": [{"label": "20"}, {"label": "25"}, {"label": "30"}], "answer": 1, "points": 15},
        ],
    },
    "reading_words": {
        "easy": [
            {"id": "rw-e1", "prompt": "Which word means the opposite of BIG?", "visual": "📖", "options": [{"label": "Small"}, {"label": "Tall"}, {"label": "Fast"}], "answer": 0, "points": 6},
            {"id": "rw-e2", "prompt": "Which word rhymes with CAT?", "visual": "📖", "options": [{"label": "Dog"}, {"label": "Hat"}, {"label": "Sun"}], "answer": 1, "points": 6},
            {"id": "rw-e3", "prompt": "Pick the correctly spelled word.", "visual": "✏️", "options": [{"label": "Skool"}, {"label": "School"}, {"label": "Scool"}], "answer": 1, "points": 6},
        ],
        "medium": [
            {"id": "rw-m1", "prompt": "Which word is a NOUN in: 'The dog ran fast'?", "visual": "📖", "options": [{"label": "Ran"}, {"label": "Dog"}, {"label": "Fast"}], "answer": 1, "points": 10},
            {"id": "rw-m2", "prompt": "What is the plural of 'child'?", "visual": "📖", "options": [{"label": "Childs"}, {"label": "Children"}, {"label": "Childes"}], "answer": 1, "points": 10},
            {"id": "rw-m3", "prompt": "Which sentence is correctly punctuated?", "visual": "✏️", "options": [{"label": "i am happy"}, {"label": "I am happy."}, {"label": "I am happy"}], "answer": 1, "points": 10},
        ],
        "hard": [
            {"id": "rw-h1", "prompt": "Which word is a SYNONYM for 'happy'?", "visual": "📖", "options": [{"label": "Joyful"}, {"label": "Angry"}, {"label": "Tired"}], "answer": 0, "points": 15},
            {"id": "rw-h2", "prompt": "Choose the correct past tense of 'go'.", "visual": "✏️", "options": [{"label": "Goed"}, {"label": "Went"}, {"label": "Gone"}], "answer": 1, "points": 15},
            {"id": "rw-h3", "prompt": "Which word does NOT belong: apple, banana, carrot, mango?", "visual": "📖", "options": [{"label": "Apple"}, {"label": "Carrot"}, {"label": "Mango"}], "answer": 1, "points": 15},
        ],
    },
    "math_challenge": {
        "easy": [
            {"id": "mc-e1", "prompt": "What is 1/2 of 20?", "visual": "🔢", "options": [{"label": "5"}, {"label": "10"}, {"label": "15"}], "answer": 1, "points": 8},
            {"id": "mc-e2", "prompt": "What is 25% of 100?", "visual": "🔢", "options": [{"label": "20"}, {"label": "25"}, {"label": "30"}], "answer": 1, "points": 8},
            {"id": "mc-e3", "prompt": "What is 12 x 5?", "visual": "✖️", "options": [{"label": "55"}, {"label": "60"}, {"label": "65"}], "answer": 1, "points": 8},
        ],
        "medium": [
            {"id": "mc-m1", "prompt": "Simplify 6/8 to its lowest form.", "visual": "🔢", "options": [{"label": "3/4"}, {"label": "2/3"}, {"label": "1/2"}], "answer": 0, "points": 12},
            {"id": "mc-m2", "prompt": "What is the area of a rectangle 4cm x 5cm?", "visual": "📐", "options": [{"label": "18 cm²"}, {"label": "20 cm²"}, {"label": "22 cm²"}], "answer": 1, "points": 12},
            {"id": "mc-m3", "prompt": "What is 7² (7 squared)?", "visual": "🔢", "options": [{"label": "14"}, {"label": "49"}, {"label": "56"}], "answer": 1, "points": 12},
        ],
        "hard": [
            {"id": "mc-h1", "prompt": "A shirt costs ₹800 with a 25% discount. What is the sale price?", "visual": "🧮", "options": [{"label": "₹600"}, {"label": "₹700"}, {"label": "₹750"}], "answer": 0, "points": 18},
            {"id": "mc-h2", "prompt": "What is the next number: 2, 4, 8, 16, __?", "visual": "🔢", "options": [{"label": "24"}, {"label": "32"}, {"label": "20"}], "answer": 1, "points": 18},
            {"id": "mc-h3", "prompt": "If x + 5 = 12, what is x?", "visual": "🧮", "options": [{"label": "6"}, {"label": "7"}, {"label": "8"}], "answer": 1, "points": 18},
        ],
    },
    "science_explorer": {
        "easy": [
            {"id": "se-e1", "prompt": "Which of these is a LIVING thing?", "visual": "🌱", "options": [{"label": "Plant"}, {"label": "Rock"}, {"label": "Chair"}], "answer": 0, "points": 8},
            {"id": "se-e2", "prompt": "What do plants need to make food?", "visual": "☀️", "options": [{"label": "Sunlight"}, {"label": "Moonlight"}, {"label": "Darkness"}], "answer": 0, "points": 8},
            {"id": "se-e3", "prompt": "Which state of matter is WATER at room temperature?", "visual": "💧", "options": [{"label": "Solid"}, {"label": "Liquid"}, {"label": "Gas"}], "answer": 1, "points": 8},
        ],
        "medium": [
            {"id": "se-m1", "prompt": "Which organ pumps blood through your body?", "visual": "🫀", "options": [{"label": "Lungs"}, {"label": "Heart"}, {"label": "Stomach"}], "answer": 1, "points": 12},
            {"id": "se-m2", "prompt": "What gas do humans breathe IN to survive?", "visual": "🫁", "options": [{"label": "Oxygen"}, {"label": "Carbon dioxide"}, {"label": "Nitrogen"}], "answer": 0, "points": 12},
            {"id": "se-m3", "prompt": "Which planet is known as the Red Planet?", "visual": "🪐", "options": [{"label": "Venus"}, {"label": "Mars"}, {"label": "Jupiter"}], "answer": 1, "points": 12},
        ],
        "hard": [
            {"id": "se-h1", "prompt": "What is the process by which plants make their food called?", "visual": "🌿", "options": [{"label": "Respiration"}, {"label": "Photosynthesis"}, {"label": "Digestion"}], "answer": 1, "points": 18},
            {"id": "se-h2", "prompt": "Which force pulls objects toward the Earth?", "visual": "🌍", "options": [{"label": "Magnetism"}, {"label": "Gravity"}, {"label": "Friction"}], "answer": 1, "points": 18},
            {"id": "se-h3", "prompt": "What do we call animals that eat only plants?", "visual": "🐇", "options": [{"label": "Carnivores"}, {"label": "Herbivores"}, {"label": "Omnivores"}], "answer": 1, "points": 18},
        ],
    },
}


def get_world(world_id: str):
    return WORLDS.get(world_id)


def get_questions(topic: str, difficulty: str):
    return QUESTIONS.get(topic, {}).get(difficulty, [])
