from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# ─────────────────────────────────────────────
#  YOGA DATA  (28 poses across 4 health issues)
# ─────────────────────────────────────────────
YOGA_DATA = {
    "back_pain": {
        "title": "Back Pain Relief",
        "icon": "🦴",
        "color": "#E8A87C",
        "description": "Strengthen and stretch your spine with these therapeutic poses",
        "poses": [
            {
                "id": "cat_cow",
                "name": "Cat-Cow Pose",
                "sanskrit": "Marjaryasana-Bitilasana",
                "duration": 12,
                "image": "cat_cow.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Stretches spine and neck",
                    "Massages digestive organs",
                    "Relieves lower back tension",
                    "Improves posture"
                ],
                "steps": [
                    "Start on hands and knees in a tabletop position",
                    "Wrists directly under shoulders, knees under hips",
                    "Inhale: drop belly, lift chest and tailbone (Cow)",
                    "Exhale: round spine toward ceiling, tuck chin (Cat)",
                    "Flow smoothly between both positions"
                ],
                "breathing": ["Inhale into Cow", "Exhale into Cat"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 90, "right_knee": 90},
                "corrections": {
                    "left_hip": "Keep hips aligned over knees",
                    "right_hip": "Keep hips aligned over knees",
                    "left_knee": "Maintain 90° at the knee",
                    "right_knee": "Maintain 90° at the knee"
                }
            },
            {
                "id": "child_pose",
                "name": "Child's Pose",
                "sanskrit": "Balasana",
                "duration": 15,
                "image": "child_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Deeply stretches lower back",
                    "Relieves stress and fatigue",
                    "Gently stretches hips and thighs",
                    "Calms the nervous system"
                ],
                "steps": [
                    "Kneel on mat, big toes touching",
                    "Sit back on your heels",
                    "Extend arms forward, forehead to mat",
                    "Breathe deeply into your back",
                    "Hold and relax with every exhale"
                ],
                "breathing": ["Inhale deeply", "Exhale and sink deeper"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 150, "right_knee": 150},
                "corrections": {
                    "left_hip": "Sink hips toward heels",
                    "right_hip": "Sink hips toward heels",
                    "left_knee": "Keep knees together or wide",
                    "right_knee": "Keep knees together or wide"
                }
            },
            {
                "id": "cobra",
                "name": "Cobra Pose",
                "sanskrit": "Bhujangasana",
                "duration": 12,
                "image": "cobra.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Strengthens spine muscles",
                    "Stretches chest and shoulders",
                    "Reduces lower back stiffness",
                    "Improves circulation"
                ],
                "steps": [
                    "Lie face down, legs extended",
                    "Place hands under shoulders",
                    "Press feet into mat firmly",
                    "Inhale and lift chest off mat",
                    "Keep elbows slightly bent, gaze forward"
                ],
                "breathing": ["Inhale to rise", "Exhale to hold", "Inhale deeper"],
                "keyAngles": {"left_elbow": 150, "right_elbow": 150, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {
                    "left_elbow": "Keep elbows close to body",
                    "right_elbow": "Keep elbows close to body",
                    "left_shoulder": "Roll shoulders back and down",
                    "right_shoulder": "Roll shoulders back and down"
                }
            },
            {
                "id": "bridge",
                "name": "Bridge Pose",
                "sanskrit": "Setu Bandhasana",
                "duration": 15,
                "image": "bridge.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Strengthens glutes and lower back",
                    "Stretches chest and spine",
                    "Improves hip flexibility",
                    "Relieves back pain"
                ],
                "steps": [
                    "Lie on back, knees bent, feet flat",
                    "Arms beside body, palms down",
                    "Inhale and lift hips toward ceiling",
                    "Clasp hands beneath your back",
                    "Hold and breathe steadily"
                ],
                "breathing": ["Inhale to lift", "Exhale and hold", "Breathe steadily"],
                "keyAngles": {"left_knee": 90, "right_knee": 90, "left_hip": 135, "right_hip": 135},
                "corrections": {
                    "left_knee": "Keep knees hip-width apart",
                    "right_knee": "Keep knees hip-width apart",
                    "left_hip": "Lift hips higher",
                    "right_hip": "Lift hips higher"
                }
            },
            {
                "id": "downward_dog",
                "name": "Downward Dog",
                "sanskrit": "Adho Mukha Svanasana",
                "duration": 12,
                "image": "downward_dog.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Lengthens entire spine",
                    "Strengthens arms and legs",
                    "Relieves back and neck pain",
                    "Energizes the body"
                ],
                "steps": [
                    "Start in tabletop position",
                    "Tuck toes and lift hips up and back",
                    "Straighten legs, press heels toward floor",
                    "Create an inverted V-shape",
                    "Head between arms, gaze at navel"
                ],
                "breathing": ["Inhale to lengthen", "Exhale and press heels down"],
                "keyAngles": {"left_hip": 60, "right_hip": 60, "left_knee": 170, "right_knee": 170},
                "corrections": {
                    "left_hip": "Lift hips higher toward ceiling",
                    "right_hip": "Lift hips higher toward ceiling",
                    "left_knee": "Straighten the leg more",
                    "right_knee": "Straighten the leg more"
                }
            },
            {
                "id": "sphinx",
                "name": "Sphinx Pose",
                "sanskrit": "Salamba Bhujangasana",
                "duration": 15,
                "image": "sphinx.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Gently stretches lower back",
                    "Strengthens spine",
                    "Stimulates abdominal organs",
                    "Good for herniated discs"
                ],
                "steps": [
                    "Lie on stomach, legs extended",
                    "Bring elbows under shoulders",
                    "Forearms flat on mat, parallel",
                    "Inhale and lift chest gently",
                    "Keep pelvis grounded, gaze forward"
                ],
                "breathing": ["Inhale gently", "Exhale and relax shoulders"],
                "keyAngles": {"left_elbow": 90, "right_elbow": 90, "left_shoulder": 90, "right_shoulder": 90},
                "corrections": {
                    "left_elbow": "Keep elbow directly under shoulder",
                    "right_elbow": "Keep elbow directly under shoulder",
                    "left_shoulder": "Relax shoulder away from ears",
                    "right_shoulder": "Relax shoulder away from ears"
                }
            },
            {
                "id": "supine_twist",
                "name": "Supine Twist",
                "sanskrit": "Supta Matsyendrasana",
                "duration": 12,
                "image": "supine_twist.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Releases lower back tension",
                    "Improves spinal rotation",
                    "Stretches glutes and hips",
                    "Detoxifies abdominal organs"
                ],
                "steps": [
                    "Lie on back, arms in T-shape",
                    "Bring right knee to chest",
                    "Cross right knee over to left side",
                    "Gaze right, keep both shoulders down",
                    "Repeat on other side"
                ],
                "breathing": ["Inhale to prepare", "Exhale into the twist"],
                "keyAngles": {"left_shoulder": 90, "right_shoulder": 90, "left_knee": 90, "right_knee": 90},
                "corrections": {
                    "left_shoulder": "Keep shoulder pressed to mat",
                    "right_shoulder": "Keep shoulder pressed to mat",
                    "left_knee": "Let knee fall naturally",
                    "right_knee": "Let knee fall naturally"
                }
            }
        ]
    },
    "hair_problems": {
        "title": "Hair Health",
        "icon": "💆",
        "color": "#85C1E9",
        "description": "Boost scalp circulation and reduce hair fall with these poses",
        "poses": [
            {
                "id": "headstand_prep",
                "name": "Supported Headstand Prep",
                "sanskrit": "Salamba Sirsasana Prep",
                "duration": 12,
                "image": "headstand_prep.jpg",
                "difficulty": "Intermediate",
                "benefits": [
                    "Increases blood flow to scalp",
                    "Strengthens hair follicles",
                    "Reduces hair fall",
                    "Stimulates pituitary gland"
                ],
                "steps": [
                    "Kneel and interlace fingers on mat",
                    "Place crown of head on mat",
                    "Lift knees and walk feet toward head",
                    "Keep weight on forearms, not neck",
                    "Hold and breathe steadily"
                ],
                "breathing": ["Inhale steadily", "Exhale and stabilize"],
                "keyAngles": {"left_elbow": 90, "right_elbow": 90, "left_hip": 45, "right_hip": 45},
                "corrections": {
                    "left_elbow": "Keep elbows shoulder-width",
                    "right_elbow": "Keep elbows shoulder-width",
                    "left_hip": "Keep hips over shoulders",
                    "right_hip": "Keep hips over shoulders"
                }
            },
            {
                "id": "downward_dog_hair",
                "name": "Downward Dog",
                "sanskrit": "Adho Mukha Svanasana",
                "duration": 15,
                "image": "downward_dog.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Improves scalp circulation",
                    "Relieves stress (major hair loss cause)",
                    "Nourishes hair roots",
                    "Calms the mind"
                ],
                "steps": [
                    "Start in tabletop, tuck toes",
                    "Lift hips up and back",
                    "Press heels toward floor",
                    "Head hangs freely between arms",
                    "Hold and breathe deeply"
                ],
                "breathing": ["Inhale through nose", "Exhale fully through nose"],
                "keyAngles": {"left_hip": 60, "right_hip": 60, "left_knee": 170, "right_knee": 170},
                "corrections": {
                    "left_hip": "Lift hips higher",
                    "right_hip": "Lift hips higher",
                    "left_knee": "Straighten leg more",
                    "right_knee": "Straighten leg more"
                }
            },
            {
                "id": "uttanasana",
                "name": "Standing Forward Bend",
                "sanskrit": "Uttanasana",
                "duration": 12,
                "image": "uttanasana.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Rushes blood to scalp",
                    "Reduces cortisol (stress hormone)",
                    "Improves hair texture",
                    "Stimulates nervous system"
                ],
                "steps": [
                    "Stand with feet hip-width apart",
                    "Exhale and fold forward from hips",
                    "Let head hang heavy",
                    "Grab opposite elbows or touch floor",
                    "Sway gently side to side"
                ],
                "breathing": ["Exhale to fold deeper", "Inhale to lengthen spine"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 175, "right_knee": 175},
                "corrections": {
                    "left_hip": "Fold deeper from the hip crease",
                    "right_hip": "Fold deeper from the hip crease",
                    "left_knee": "Soften the knee slightly",
                    "right_knee": "Soften the knee slightly"
                }
            },
            {
                "id": "rabbit_pose",
                "name": "Rabbit Pose",
                "sanskrit": "Sasangasana",
                "duration": 12,
                "image": "rabbit_pose.jpg",
                "difficulty": "Intermediate",
                "benefits": [
                    "Maximizes blood flow to scalp",
                    "Stimulates thyroid gland",
                    "Nourishes hair follicles",
                    "Reduces dandruff"
                ],
                "steps": [
                    "Sit in child's pose",
                    "Grab heels with both hands",
                    "Roll onto crown of head",
                    "Lift hips toward ceiling",
                    "Hold gently, breathe slowly"
                ],
                "breathing": ["Inhale to prepare", "Exhale and lift hips"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 90, "right_knee": 90},
                "corrections": {
                    "left_hip": "Lift hips straight up",
                    "right_hip": "Lift hips straight up",
                    "left_knee": "Keep knees hip-width",
                    "right_knee": "Keep knees hip-width"
                }
            },
            {
                "id": "camel_pose",
                "name": "Camel Pose",
                "sanskrit": "Ustrasana",
                "duration": 12,
                "image": "camel_pose.jpg",
                "difficulty": "Intermediate",
                "benefits": [
                    "Stimulates thyroid for hair health",
                    "Improves blood circulation",
                    "Opens chest and shoulders",
                    "Balances hormones"
                ],
                "steps": [
                    "Kneel with hips over knees",
                    "Place hands on lower back",
                    "Inhale and lift chest toward sky",
                    "Reach back and grab heels",
                    "Let head drop back gently"
                ],
                "breathing": ["Inhale to open chest", "Exhale and deepen the bend"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 90, "right_knee": 90},
                "corrections": {
                    "left_hip": "Push hips forward",
                    "right_hip": "Push hips forward",
                    "left_knee": "Keep knees hip-width apart",
                    "right_knee": "Keep knees hip-width apart"
                }
            },
            {
                "id": "sarvangasana",
                "name": "Shoulder Stand",
                "sanskrit": "Sarvangasana",
                "duration": 15,
                "image": "sarvangasana.jpg",
                "difficulty": "Intermediate",
                "benefits": [
                    "Reverses blood flow to scalp",
                    "Regulates thyroid hormones",
                    "Reduces hair thinning",
                    "Calms nervous system"
                ],
                "steps": [
                    "Lie on back, arms beside body",
                    "Lift legs and hips off ground",
                    "Support lower back with hands",
                    "Extend legs straight toward ceiling",
                    "Hold with steady breathing"
                ],
                "breathing": ["Breathe slowly and steadily", "Exhale completely each breath"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 175, "right_knee": 175},
                "corrections": {
                    "left_hip": "Keep hips over shoulders",
                    "right_hip": "Keep hips over shoulders",
                    "left_knee": "Keep legs straight",
                    "right_knee": "Keep legs straight"
                }
            },
            {
                "id": "balayam",
                "name": "Balayam (Nail Rubbing)",
                "sanskrit": "Balayam Yoga",
                "duration": 15,
                "image": "balayam.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Directly stimulates hair follicles",
                    "Prevents premature greying",
                    "Reduces hair fall significantly",
                    "Improves nail health"
                ],
                "steps": [
                    "Sit comfortably in easy pose",
                    "Curl all fingers of both hands inward",
                    "Bring fingernails of both hands together",
                    "Rub nails vigorously back and forth",
                    "Continue for duration, breathe normally"
                ],
                "breathing": ["Breathe normally", "Stay relaxed throughout"],
                "keyAngles": {"left_elbow": 90, "right_elbow": 90, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {
                    "left_elbow": "Keep arms comfortable",
                    "right_elbow": "Keep arms comfortable",
                    "left_shoulder": "Relax the shoulders",
                    "right_shoulder": "Relax the shoulders"
                }
            }
        ]
    },
    "skin_issues": {
        "title": "Skin Glow",
        "icon": "✨",
        "color": "#A9DFBF",
        "description": "Detoxify and rejuvenate your skin with these glowing poses",
        "poses": [
            {
                "id": "triangle_pose",
                "name": "Triangle Pose",
                "sanskrit": "Trikonasana",
                "duration": 12,
                "image": "triangle_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Improves blood circulation to skin",
                    "Reduces toxins via lymphatic drainage",
                    "Opens chest for better oxygenation",
                    "Tones skin and muscles"
                ],
                "steps": [
                    "Stand with feet wide apart",
                    "Turn right foot out 90 degrees",
                    "Extend arms to the sides at shoulder height",
                    "Reach right hand toward right shin or floor",
                    "Left arm points toward ceiling, gaze up"
                ],
                "breathing": ["Inhale to lengthen", "Exhale to deepen the stretch"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 175, "right_knee": 175},
                "corrections": {
                    "left_hip": "Keep hips squared to the side",
                    "right_hip": "Keep hips squared to the side",
                    "left_knee": "Don't lock the knee",
                    "right_knee": "Don't lock the knee"
                }
            },
            {
                "id": "fish_pose",
                "name": "Fish Pose",
                "sanskrit": "Matsyasana",
                "duration": 12,
                "image": "fish_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Stimulates thyroid for skin health",
                    "Opens chest for deep breathing",
                    "Improves complexion",
                    "Reduces skin dryness"
                ],
                "steps": [
                    "Lie on your back, legs extended",
                    "Place hands under hips, palms down",
                    "Inhale and lift chest off floor",
                    "Tilt head back, crown touches mat lightly",
                    "Breathe deeply into the chest"
                ],
                "breathing": ["Inhale to open chest wider", "Exhale slowly and fully"],
                "keyAngles": {"left_elbow": 170, "right_elbow": 170, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {
                    "left_elbow": "Keep arms straight under body",
                    "right_elbow": "Keep arms straight under body",
                    "left_shoulder": "Lift chest higher",
                    "right_shoulder": "Lift chest higher"
                }
            },
            {
                "id": "plow_pose",
                "name": "Plow Pose",
                "sanskrit": "Halasana",
                "duration": 12,
                "image": "plow_pose.jpg",
                "difficulty": "Intermediate",
                "benefits": [
                    "Flushes toxins from the body",
                    "Regulates hormones for clear skin",
                    "Increases blood flow to face",
                    "Reduces acne"
                ],
                "steps": [
                    "Lie on back, lift legs over head",
                    "Lower feet toward the floor behind head",
                    "Support back with hands",
                    "Keep legs straight",
                    "Hold and breathe steadily"
                ],
                "breathing": ["Breathe slowly", "Don't hold breath"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 170, "right_knee": 170},
                "corrections": {
                    "left_hip": "Keep hips over shoulders",
                    "right_hip": "Keep hips over shoulders",
                    "left_knee": "Keep legs straight",
                    "right_knee": "Keep legs straight"
                }
            },
            {
                "id": "bow_pose",
                "name": "Bow Pose",
                "sanskrit": "Dhanurasana",
                "duration": 12,
                "image": "bow_pose.jpg",
                "difficulty": "Intermediate",
                "benefits": [
                    "Massages digestive organs for detox",
                    "Improves kidney function",
                    "Enhances skin radiance",
                    "Stimulates liver for toxin removal"
                ],
                "steps": [
                    "Lie face down, arms beside body",
                    "Bend knees and grab ankles",
                    "Inhale and lift chest and thighs off mat",
                    "Rock gently on belly",
                    "Hold and breathe through the chest"
                ],
                "breathing": ["Inhale to lift higher", "Exhale and rock forward"],
                "keyAngles": {"left_knee": 90, "right_knee": 90, "left_shoulder": 90, "right_shoulder": 90},
                "corrections": {
                    "left_knee": "Keep knees hip-width",
                    "right_knee": "Keep knees hip-width",
                    "left_shoulder": "Roll shoulders back",
                    "right_shoulder": "Roll shoulders back"
                }
            },
            {
                "id": "warrior2",
                "name": "Warrior II",
                "sanskrit": "Virabhadrasana II",
                "duration": 12,
                "image": "warrior2.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Tones skin through muscle activation",
                    "Boosts circulation to extremities",
                    "Builds confidence and glow",
                    "Strengthens and firms body"
                ],
                "steps": [
                    "Stand wide, right foot out 90 degrees",
                    "Bend right knee over ankle",
                    "Extend arms parallel to floor",
                    "Gaze over right fingertips",
                    "Keep torso upright and strong"
                ],
                "breathing": ["Inhale deeply", "Exhale and sink lower"],
                "keyAngles": {"left_knee": 175, "right_knee": 90, "left_hip": 90, "right_hip": 90},
                "corrections": {
                    "left_knee": "Keep back leg straight",
                    "right_knee": "Bend front knee to 90°",
                    "left_hip": "Square hips to the side",
                    "right_hip": "Square hips to the side"
                }
            },
            {
                "id": "seated_forward",
                "name": "Seated Forward Bend",
                "sanskrit": "Paschimottanasana",
                "duration": 15,
                "image": "seated_forward.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Stimulates liver and kidneys",
                    "Flushes out skin toxins",
                    "Reduces anxiety (skin trigger)",
                    "Improves digestion"
                ],
                "steps": [
                    "Sit with legs extended in front",
                    "Inhale and lengthen spine",
                    "Exhale and fold forward from hips",
                    "Grab feet, shins, or ankles",
                    "Hold and breathe deeply"
                ],
                "breathing": ["Exhale to fold deeper", "Inhale to lengthen spine"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 170, "right_knee": 170},
                "corrections": {
                    "left_hip": "Fold from hips not waist",
                    "right_hip": "Fold from hips not waist",
                    "left_knee": "Keep legs straight",
                    "right_knee": "Keep legs straight"
                }
            },
            {
                "id": "lion_pose",
                "name": "Lion Pose",
                "sanskrit": "Simhasana",
                "duration": 10,
                "image": "lion_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Tones facial muscles",
                    "Improves blood flow to face",
                    "Reduces wrinkles naturally",
                    "Detoxifies facial skin"
                ],
                "steps": [
                    "Sit in easy pose or kneeling",
                    "Place hands on knees",
                    "Inhale through nose",
                    "Exhale: open mouth wide, stick tongue out",
                    "Roar! Eyes wide, gaze at forehead"
                ],
                "breathing": ["Inhale through nose", "Exhale forcefully through mouth"],
                "keyAngles": {"left_shoulder": 45, "right_shoulder": 45, "left_elbow": 160, "right_elbow": 160},
                "corrections": {
                    "left_shoulder": "Relax shoulders down",
                    "right_shoulder": "Relax shoulders down",
                    "left_elbow": "Keep arms straight on knees",
                    "right_elbow": "Keep arms straight on knees"
                }
            }
        ]
    },
    "stress_anxiety": {
        "title": "Stress & Anxiety",
        "icon": "🧘",
        "color": "#D7BDE2",
        "description": "Calm your mind and nervous system with these restorative poses",
        "poses": [
            {
                "id": "easy_pose",
                "name": "Easy Pose with Breathing",
                "sanskrit": "Sukhasana",
                "duration": 15,
                "image": "easy_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Calms the mind instantly",
                    "Activates parasympathetic nervous system",
                    "Reduces anxiety and stress",
                    "Improves focus and clarity"
                ],
                "steps": [
                    "Sit cross-legged on mat",
                    "Rest hands on knees, palms up",
                    "Close eyes, lengthen spine",
                    "Inhale for 4 counts",
                    "Exhale for 6 counts, repeat"
                ],
                "breathing": ["Inhale for 4 counts", "Exhale for 6 counts"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 90, "right_knee": 90},
                "corrections": {
                    "left_hip": "Sit tall, don't slouch",
                    "right_hip": "Sit tall, don't slouch",
                    "left_knee": "Let knees relax naturally",
                    "right_knee": "Let knees relax naturally"
                }
            },
            {
                "id": "legs_up_wall",
                "name": "Legs Up the Wall",
                "sanskrit": "Viparita Karani",
                "duration": 15,
                "image": "legs_up_wall.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Deeply calms the nervous system",
                    "Reduces anxiety and insomnia",
                    "Relieves tired legs",
                    "Lowers blood pressure"
                ],
                "steps": [
                    "Sit sideways to a wall",
                    "Swing legs up as you lie back",
                    "Rest legs flat against wall",
                    "Arms open at sides, palms up",
                    "Close eyes and breathe naturally"
                ],
                "breathing": ["Breathe naturally", "Let body fully relax"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 175, "right_knee": 175},
                "corrections": {
                    "left_hip": "Keep hips close to wall",
                    "right_hip": "Keep hips close to wall",
                    "left_knee": "Keep legs straight on wall",
                    "right_knee": "Keep legs straight on wall"
                }
            },
            {
                "id": "forward_fold_stress",
                "name": "Standing Forward Fold",
                "sanskrit": "Uttanasana",
                "duration": 12,
                "image": "uttanasana.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Immediately calms the brain",
                    "Releases neck and shoulder tension",
                    "Reduces anxiety quickly",
                    "Increases serotonin"
                ],
                "steps": [
                    "Stand, feet hip-width apart",
                    "Exhale and fold forward",
                    "Bend knees generously",
                    "Hold opposite elbows, sway gently",
                    "Let head be completely heavy"
                ],
                "breathing": ["Exhale long and slow", "Inhale gently"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 150, "right_knee": 150},
                "corrections": {
                    "left_hip": "Fold from hips",
                    "right_hip": "Fold from hips",
                    "left_knee": "Bend knees as needed",
                    "right_knee": "Bend knees as needed"
                }
            },
            {
                "id": "corpse_pose",
                "name": "Corpse Pose",
                "sanskrit": "Savasana",
                "duration": 15,
                "image": "corpse_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Complete nervous system reset",
                    "Eliminates stress and fatigue",
                    "Lowers heart rate",
                    "Integrates yoga benefits"
                ],
                "steps": [
                    "Lie flat on your back",
                    "Legs slightly apart, arms at sides",
                    "Palms face upward, eyes closed",
                    "Consciously relax every body part",
                    "Simply breathe and let go"
                ],
                "breathing": ["Breathe naturally", "Don't control the breath"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 175, "right_knee": 175},
                "corrections": {
                    "left_hip": "Let legs fall open naturally",
                    "right_hip": "Let legs fall open naturally",
                    "left_knee": "Don't tense the legs",
                    "right_knee": "Don't tense the legs"
                }
            },
            {
                "id": "seated_twist",
                "name": "Seated Spinal Twist",
                "sanskrit": "Ardha Matsyendrasana",
                "duration": 12,
                "image": "seated_twist.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Releases stored tension in spine",
                    "Stimulates nervous system positively",
                    "Reduces fatigue",
                    "Improves focus"
                ],
                "steps": [
                    "Sit with legs extended",
                    "Bend right knee, foot beside left knee",
                    "Left arm hooks outside right knee",
                    "Right hand behind you for support",
                    "Twist and gaze over right shoulder"
                ],
                "breathing": ["Inhale to lengthen", "Exhale to twist deeper"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 170, "right_knee": 90},
                "corrections": {
                    "left_hip": "Sit tall on sitting bones",
                    "right_hip": "Keep hips level",
                    "left_knee": "Keep straight leg active",
                    "right_knee": "Keep foot flat on floor"
                }
            },
            {
                "id": "wide_angle",
                "name": "Wide Angle Seated Bend",
                "sanskrit": "Upavistha Konasana",
                "duration": 12,
                "image": "wide_angle.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Deeply calming and grounding",
                    "Opens hips to release emotional stress",
                    "Stimulates abdominal organs",
                    "Reduces anxiety"
                ],
                "steps": [
                    "Sit and open legs wide in a V-shape",
                    "Flex feet, toes pointing up",
                    "Inhale and lengthen spine",
                    "Exhale and walk hands forward",
                    "Hold and breathe into hips"
                ],
                "breathing": ["Exhale to fold forward", "Inhale to lift slightly"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 175, "right_knee": 175},
                "corrections": {
                    "left_hip": "Keep hips on ground",
                    "right_hip": "Keep hips on ground",
                    "left_knee": "Keep leg straight",
                    "right_knee": "Keep leg straight"
                }
            },
            {
                "id": "childs_pose_stress",
                "name": "Extended Child's Pose",
                "sanskrit": "Utthita Balasana",
                "duration": 15,
                "image": "child_pose.jpg",
                "difficulty": "Beginner",
                "benefits": [
                    "Ultimate stress-relief pose",
                    "Soothes the nervous system",
                    "Releases shoulder tension",
                    "Promotes deep calm"
                ],
                "steps": [
                    "Kneel, big toes touching",
                    "Knees wide apart",
                    "Stretch arms fully forward on mat",
                    "Rest forehead on mat",
                    "Sink and breathe into the back"
                ],
                "breathing": ["Inhale into the back body", "Exhale and melt deeper"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 150, "right_knee": 150},
                "corrections": {
                    "left_hip": "Sink hips toward heels",
                    "right_hip": "Sink hips toward heels",
                    "left_knee": "Spread knees wider for comfort",
                    "right_knee": "Spread knees wider for comfort"
                }
            }
        ]
    }
}

# ═══════════════════════════════════════════════════════════
#  POSE IMAGE MAP  (sanskrit_id → filename in static/images/)
# ═══════════════════════════════════════════════════════════
POSE_IMAGE_MAP = {
    # Back Pain
    "cat_cow":        "cat_cow.jpg",
    "child_pose":     "child_pose.jpg",
    "cobra":          "cobra.jpg",
    "bridge":         "bridge.jpg",
    "downward_dog":   "downward_dog.jpg",
    "sphinx":         "sphinx.jpg",
    "supine_twist":   "supine_twist.jpg",
    # Hair
    "headstand_prep":       "headstand_prep.jpg",
    "downward_dog_hair":    "downward_dog.jpg",
    "uttanasana":           "uttanasana.jpg",
    "rabbit_pose":          "rabbit_pose.jpg",
    "camel_pose":           "camel_pose.jpg",
    "sarvangasana":         "sarvangasana.jpg",
    "balayam":              "balayam.jpg",
    # Skin
    "triangle_pose":        "triangle_pose.jpg",
    "fish_pose":            "fish_pose.jpg",
    "plow_pose":            "plow_pose.jpg",
    "bow_pose":             "bow_pose.jpg",
    "warrior2":             "warrior2.jpg",
    "seated_forward":       "seated_forward.jpg",
    "lion_pose":            "lion_pose.jpg",
    # Stress
    "easy_pose":            "easy_pose.jpg",
    "legs_up_wall":         "legs_up_wall.jpg",
    "forward_fold_stress":  "uttanasana.jpg",
    "corpse_pose":          "corpse_pose.jpg",
    "seated_twist":         "seated_twist.jpg",
    "wide_angle":           "wide_angle.jpg",
    "childs_pose_stress":   "child_pose.jpg",
}


# ═══════════════════════════════════════════════════════════
#  SMART CHATBOT  – NLP intent engine (keyword + context)
# ═══════════════════════════════════════════════════════════

# Knowledge base – each intent has keywords + rich response
CHATBOT_KB = [
    {
        "intent": "greeting",
        "keywords": ["hello","hi","hey","namaste","good morning","good evening","greetings","sup"],
        "response": "🙏 Namaste! I'm your Yoga AI guide. Ask me anything — pose suggestions, benefits, routines, or general yoga questions!"
    },
    # ── Health-specific intents ──────────────────────────
    {
        "intent": "hair",
        "keywords": ["hair","hairfall","hair fall","hair loss","hair growth","scalp","dandruff","greying","bald","thinning","good for hair","yoga for hair","hair yoga","hair problem"],
        "response": "💆 **Yoga for Hair Health:**\n\n• **Downward Dog** – inverts blood flow to scalp\n• **Shoulder Stand (Sarvangasana)** – stimulates thyroid for hormonal balance\n• **Rabbit Pose** – maximizes scalp circulation\n• **Standing Forward Bend** – rushes blood to hair roots\n• **Balayam** – rub fingernails together daily for 10 mins\n\n✨ *Consistency for 4–6 weeks shows visible improvement. Also reduce stress — it's the #1 cause of hair fall!*",
        "quick_actions": [{"label": "Start Hair Session", "url": "/poses/hair_problems"}]
    },
    {
        "intent": "back_pain",
        "keywords": ["back","spine","lower back","backache","back pain","lumbar","sciatica","disc","posture","slouch","hunchback"],
        "response": "🦴 **Yoga for Back Pain:**\n\n• **Cat-Cow** – massages and mobilizes the spine\n• **Child's Pose** – deeply decompresses lower back\n• **Cobra Pose** – strengthens spinal muscles\n• **Bridge Pose** – targets glutes and lower back\n• **Supine Twist** – releases stored spinal tension\n\n⚠️ *Move within your pain-free range. Avoid forward folds in acute pain. Always consult a doctor for severe pain.*",
        "quick_actions": [{"label": "Start Back Pain Session", "url": "/poses/back_pain"}]
    },
    {
        "intent": "skin",
        "keywords": ["skin","acne","pimple","glow","complexion","face","wrinkle","dark spots","oily skin","dry skin","clear skin","skin care"],
        "response": "✨ **Yoga for Glowing Skin:**\n\n• **Fish Pose** – opens chest, oxygenates skin\n• **Lion Pose** – tones all 57 facial muscles!\n• **Plow Pose** – flushes toxins, clears acne\n• **Triangle Pose** – improves lymphatic drainage\n• **Bow Pose** – stimulates liver for detox\n\n💡 *Yoga reduces cortisol (stress hormone) — the root cause of most skin issues. 21-day practice = visible skin transformation!*",
        "quick_actions": [{"label": "Start Skin Session", "url": "/poses/skin_issues"}]
    },
    {
        "intent": "stress",
        "keywords": ["stress","anxiety","tension","worry","panic","nervous","overthinking","mental","depression","mood","calm","relax","sleep","insomnia","tired","fatigue","burnout"],
        "response": "🧘 **Yoga for Stress & Anxiety:**\n\n• **Easy Pose + 4-7-8 Breathing** – instant calm\n• **Legs Up the Wall** – activates parasympathetic system\n• **Child's Pose** – deeply soothing, like a reset button\n• **Corpse Pose (Savasana)** – complete nervous system reset\n• **Seated Spinal Twist** – releases tension stored in spine\n\n🌿 *Even 10 minutes of these poses lowers cortisol by up to 30%. Breathe slowly — your nervous system follows your breath.*",
        "quick_actions": [{"label": "Start Stress Session", "url": "/poses/stress_anxiety"}]
    },
    {
        "intent": "digestion",
        "keywords": ["digestion","stomach","constipation","gas","bloating","ibs","gut","bowel","acidity","indigestion","liver","kidney"],
        "response": "🫁 **Yoga for Digestion:**\n\n• **Wind-Relieving Pose (Pawanmuktasana)** – relieves gas\n• **Seated Forward Bend** – stimulates digestive organs\n• **Bow Pose** – massages stomach and intestines\n• **Supine Twist** – wrings out and detoxes the gut\n• **Cat-Cow** – gentle massage for digestive tract\n\n💡 *Practice on an empty stomach (2-3 hrs after meal). Kapalbhati pranayama for 5 mins daily transforms digestion!*"
    },
    {
        "intent": "weight",
        "keywords": ["weight","fat","obesity","belly","tummy","slim","lose weight","calories","metabolism","burn"],
        "response": "🔥 **Yoga for Weight Management:**\n\n• **Surya Namaskar** – burns 13 calories/round\n• **Warrior Series** – builds lean muscle\n• **Boat Pose** – intense core activation\n• **Plank Pose** – full body toning\n• **Twisted Chair Pose** – boosts metabolism\n\n⚡ *10 rounds of Surya Namaskar burns more calories than 30 mins of jogging! Combine with a balanced diet.*"
    },
    # ── Pose-specific ────────────────────────────────────
    {
        "intent": "surya_namaskar",
        "keywords": ["surya namaskar","sun salutation","sun salute","surya"],
        "response": "☀️ **Surya Namaskar (Sun Salutation):**\n\n12 poses in a flowing sequence:\n1. Prayer Pose → 2. Raised Arms → 3. Forward Fold → 4. Low Lunge → 5. Plank → 6. Eight-Point → 7. Cobra → 8. Downward Dog → 9. Low Lunge → 10. Forward Fold → 11. Raised Arms → 12. Prayer\n\n🌟 *Benefits: Full-body workout, 13 cal/round, improves flexibility, boosts energy. Do 5–12 rounds every morning!*"
    },
    {
        "intent": "meditation",
        "keywords": ["meditation","meditate","mindfulness","focus","concentration","mind","dhyana"],
        "response": "🕉️ **Starting Meditation:**\n\n**Beginner routine (10 min):**\n1. Sit in Easy Pose or on chair\n2. Close eyes, spine straight\n3. Inhale 4 counts → Hold 4 → Exhale 6\n4. When mind wanders, gently return to breath\n5. End with 3 deep breaths + open eyes slowly\n\n✨ *Consistency beats duration. 10 min daily for 30 days rewires your stress response.*"
    },
    {
        "intent": "pranayama",
        "keywords": ["pranayama","breathing","breath","breathe","inhale","exhale","ujjayi","kapalbhati","anulom vilom","bhramari","nadi shodhana"],
        "response": "🌬️ **Pranayama Guide:**\n\n• **Nadi Shodhana** (Alternate Nostril) – balances brain hemispheres\n• **Kapalbhati** – detoxifies lungs, boosts metabolism\n• **Ujjayi** – ocean breath, calms nerves during practice\n• **Bhramari** – bee hum, reduces anxiety instantly\n• **4-7-8 Breathing** – sleep aid, anxiety relief\n\n💡 *Always do pranayama before asanas for best results.*"
    },
    # ── General yoga ─────────────────────────────────────
    {
        "intent": "what_is_yoga",
        "keywords": ["what is yoga","yoga kya hai","explain yoga","define yoga","meaning of yoga"],
        "response": "📖 **What is Yoga?**\n\nYoga is a 5,000-year-old Indian science uniting body, mind, and spirit. The word 'Yoga' means 'union' in Sanskrit.\n\n**4 main paths:**\n• **Hatha Yoga** – physical postures\n• **Raja Yoga** – meditation and mind control\n• **Bhakti Yoga** – devotion\n• **Karma Yoga** – selfless action\n\n🌿 *Modern yoga (Hatha) improves flexibility, strength, stress levels, sleep quality, and overall health.*"
    },
    {
        "intent": "beginner",
        "keywords": ["beginner","start","new to yoga","first time","basics","how to start","easy poses","simple"],
        "response": "🌱 **Beginner's Yoga Guide:**\n\n**Week 1–2:** Focus on:\n• Mountain Pose, Child's Pose, Cat-Cow, Downward Dog\n• Just 15–20 mins daily\n\n**Week 3–4:** Add:\n• Warrior I & II, Bridge, Cobra\n• Build to 30 mins\n\n**Golden rules:**\n1. Never force a stretch\n2. Breathe through discomfort\n3. Consistency > intensity\n4. Warm up for 5 mins first\n\n✅ *This app's sessions are perfectly structured for beginners!*"
    },
    {
        "intent": "routine",
        "keywords": ["routine","daily routine","schedule","plan","morning yoga","evening yoga","how long","how many days"],
        "response": "📅 **Recommended Daily Yoga Routine:**\n\n**Morning (20–30 min):**\n☀️ 5 min warm-up → 5 rounds Surya Namaskar → 3 targeted poses → 5 min Savasana\n\n**Evening (15 min):**\n🌙 Forward folds → Spinal twists → Legs Up the Wall → Breathing\n\n**Weekly plan:**\n• Mon/Wed/Fri – Active poses (strength)\n• Tue/Thu – Restorative (flexibility)\n• Sat – Full session (45 min)\n• Sun – Rest or 10 min meditation\n\n🎯 *Pick one health goal and stick to it for 30 days!*"
    },
    {
        "intent": "benefits",
        "keywords": ["benefits","advantages","why yoga","good for","helps with","improve","health benefits"],
        "response": "🌟 **Benefits of Regular Yoga Practice:**\n\n**Physical:**\n• Improved flexibility (20–35% in 8 weeks)\n• Stronger core and back muscles\n• Better posture and balance\n• Enhanced lung capacity\n\n**Mental:**\n• 30% reduction in cortisol (stress hormone)\n• Better sleep quality\n• Improved focus and memory\n• Reduced anxiety and depression\n\n**Long-term:**\n• Lower blood pressure\n• Better digestion\n• Stronger immunity\n• Slower aging (telomere protection)\n\n🕉️ *Science-backed results begin showing in just 21 days!*"
    },
    {
        "intent": "flexibility",
        "keywords": ["flexible","flexibility","stiff","tight","stretch","hamstring","hip","not flexible"],
        "response": "🤸 **Improving Flexibility:**\n\n*You don't need to be flexible to start yoga — you do yoga TO become flexible!*\n\n**Best poses for flexibility:**\n• **Seated Forward Bend** – hamstrings\n• **Butterfly Pose** – inner thighs/hips\n• **Lizard Pose** – hip flexors\n• **Wide-Angle Bend** – inner groin\n• **Supine Twist** – spine/glutes\n\n⏱️ *Hold each pose 30–90 seconds. You'll notice improvement within 2–3 weeks.*"
    },
    {
        "intent": "chakra",
        "keywords": ["chakra","energy","aura","kundalini","chakras","root","crown","heart","third eye"],
        "response": "🔮 **The 7 Chakras:**\n\n• **Root (Muladhara)** – security, grounding → Warrior poses\n• **Sacral (Svadhisthana)** – creativity → Hip openers\n• **Solar Plexus (Manipura)** – confidence → Boat pose\n• **Heart (Anahata)** – love, compassion → Cobra, Camel\n• **Throat (Vishuddha)** – expression → Fish, Lion pose\n• **Third Eye (Ajna)** – intuition → Child's pose, meditation\n• **Crown (Sahasrara)** – consciousness → Headstand\n\n✨ *Balancing all 7 brings physical and emotional harmony.*"
    },
    {
        "intent": "mediapipe",
        "keywords": ["mediapipe","pose detection","detection","camera","accuracy","keypoints","skeleton","ai","computer vision"],
        "response": "🤖 **How Our AI Pose Detection Works:**\n\n1. **MediaPipe BlazePose** detects 33 body keypoints in real-time\n2. Joint angles are calculated at hip, knee, elbow, shoulder\n3. Your angles are compared to the ideal pose angles\n4. **Score = max(0, 100 - |your_angle - ideal| × 2)**\n5. Corrections shown when any joint scores below 70%\n\n📷 *Runs entirely in your browser — no data is sent to any server!*"
    },
    {
        "intent": "time",
        "keywords": ["best time","when to practice","morning","evening","night","timing","what time"],
        "response": "⏰ **Best Time to Practice Yoga:**\n\n**Morning (6–8 AM) – BEST:**\n• Mind is fresh and clear\n• Sets a positive tone for the day\n• Brahma Muhurta (4–6 AM) is considered ideal in Ayurveda\n\n**Evening (5–7 PM):**\n• Body is warmer, more flexible\n• Great for stress relief after work\n\n**Avoid:**\n• Within 2–3 hrs of a heavy meal\n• Late at night (stimulating poses)\n\n🌅 *Pick a time you can commit to daily — consistency beats perfect timing!*"
    },
    {
        "intent": "equipment",
        "keywords": ["mat","block","strap","equipment","prop","clothes","what do i need","setup"],
        "response": "🛒 **Yoga Equipment Guide:**\n\n**Essential:**\n• Non-slip mat (4–6mm) — most important!\n• Comfortable, stretchy clothing\n• Water bottle\n\n**Helpful:**\n• Yoga blocks (2) — for beginners, modifying poses\n• Yoga strap — for flexibility limitations\n• Bolster — for restorative poses\n\n**For joint issues:**\n• Thicker mat (6–8mm)\n• Knee pad\n\n💡 *You can start with just a mat and comfortable clothes. No fancy gear needed!*"
    },
    {
        "intent": "injury",
        "keywords": ["injury","hurt","pain","knee","neck","shoulder","wrist","modification","modify","disabled","pregnant"],
        "response": "⚠️ **Practicing with Injuries:**\n\n**General rules:**\n• Always consult your doctor first\n• Never push through sharp pain\n• Work within your pain-free range\n\n**Common modifications:**\n• Knee issues → Skip deep lunges, use blocks\n• Wrist pain → Fists or forearms instead of palms\n• Neck issues → Keep head neutral in inversions\n• Back issues → Avoid deep forward folds when acute\n\n🙏 *Yoga should feel therapeutic, not painful. Modify freely!*"
    },
]

# Fallback for unrecognized intents
CHATBOT_FALLBACK = [
    "🙏 Namaste! I didn't quite catch that. Try asking about: back pain, hair, skin, stress, breathing, poses, or routines!",
    "🧘 Interesting question! Could you rephrase? I understand topics like: yoga benefits, specific poses, health issues, and daily routines.",
    "✨ I'm still learning! Try asking: 'yoga for hair fall', 'poses for back pain', 'breathing exercises', or 'daily routine'.",
]
_fallback_idx = [0]

def nlp_chatbot(message: str) -> dict:
    """
    Keyword-based NLP intent matcher.
    Returns {response, quick_actions, intent}
    """
    msg = message.lower().strip()
    # Remove punctuation for better matching
    clean = ''.join(c if c.isalnum() or c.isspace() else ' ' for c in msg)

    best_intent = None
    best_score  = 0

    for item in CHATBOT_KB:
        score = 0
        for kw in item["keywords"]:
            if kw in clean:
                # Longer keyword matches = higher confidence
                score += len(kw.split())
        if score > best_score:
            best_score  = score
            best_intent = item

    if best_intent and best_score > 0:
        return {
            "response":      best_intent["response"],
            "quick_actions": best_intent.get("quick_actions", []),
            "intent":        best_intent["intent"],
            "confidence":    min(100, best_score * 25)
        }
    else:
        # Cycle through fallback messages
        resp = CHATBOT_FALLBACK[_fallback_idx[0] % len(CHATBOT_FALLBACK)]
        _fallback_idx[0] += 1
        return {"response": resp, "quick_actions": [], "intent": "unknown", "confidence": 0}


# ═══════════════════════════════════════════════════════════
#  DAILY PLAN  – rotates based on day of week
# ═══════════════════════════════════════════════════════════
import datetime

DAILY_PLANS = {
    0: {"issue": "back_pain",      "title": "Monday Back Care",       "emoji": "🦴", "reason": "Start the week strong — relieve weekend stiffness"},
    1: {"issue": "stress_anxiety", "title": "Tuesday Calm",           "emoji": "🧘", "reason": "Mid-week reset — calm your mind and nervous system"},
    2: {"issue": "skin_issues",    "title": "Wednesday Glow Day",     "emoji": "✨", "reason": "Midweek refresh — detox and rejuvenate your skin"},
    3: {"issue": "hair_problems",  "title": "Thursday Hair Care",     "emoji": "💆", "reason": "Boost scalp circulation with targeted inversion poses"},
    4: {"issue": "stress_anxiety", "title": "Friday Wind-Down",       "emoji": "🌿", "reason": "End the work week — release accumulated stress"},
    5: {"issue": "back_pain",      "title": "Saturday Spine Reset",   "emoji": "💪", "reason": "Weekend deep practice — strengthen and mobilize your spine"},
    6: {"issue": "skin_issues",    "title": "Sunday Glow & Restore",  "emoji": "🌸", "reason": "Weekly restoration — detox, glow and prepare for the week"},
}


def get_daily_plan():
    dow = datetime.datetime.now().weekday()
    plan = DAILY_PLANS[dow].copy()
    issue_data = YOGA_DATA[plan["issue"]]
    plan["issue_title"]  = issue_data["title"]
    plan["issue_color"]  = issue_data["color"]
    plan["pose_count"]   = len(issue_data["poses"])
    plan["preview_poses"] = [
        {"name": p["name"], "duration": p["duration"]}
        for p in issue_data["poses"][:3]
    ]
    return plan


# ═══════════════════════════════════════════════════════════
#  ROUTES
# ═══════════════════════════════════════════════════════════
@app.route('/')
def index():
    issues = {k: {"title": v["title"], "icon": v["icon"], "color": v["color"], "description": v["description"]}
              for k, v in YOGA_DATA.items()}
    daily  = get_daily_plan()
    return render_template('index.html', issues=issues, daily=daily)


@app.route('/poses/<issue_id>')
def poses(issue_id):
    if issue_id not in YOGA_DATA:
        return "Issue not found", 404
    issue = YOGA_DATA[issue_id]
    return render_template('poses.html', issue=issue, issue_id=issue_id)


@app.route('/instruction/<issue_id>/<pose_id>')
def instruction(issue_id, pose_id):
    issue = YOGA_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    pose = next((p for p in issue['poses'] if p['id'] == pose_id), None)
    if not pose:
        return "Pose not found", 404
    pose_index = next((i for i, p in enumerate(issue['poses']) if p['id'] == pose_id), 0)
    total_poses = len(issue['poses'])
    image_file  = POSE_IMAGE_MAP.get(pose_id, "cat_cow.jpg")
    return render_template('instruction.html', pose=pose, issue_id=issue_id,
                           issue=issue, issue_title=issue['title'],
                           pose_index=pose_index, total_poses=total_poses,
                           image_file=image_file)


@app.route('/detect/<issue_id>/<pose_id>')
def detect(issue_id, pose_id):
    issue = YOGA_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    pose = next((p for p in issue['poses'] if p['id'] == pose_id), None)
    if not pose:
        return "Pose not found", 404
    pose_index = next((i for i, p in enumerate(issue['poses']) if p['id'] == pose_id), 0)
    total_poses = len(issue['poses'])
    next_pose   = issue['poses'][pose_index + 1] if pose_index + 1 < total_poses else None
    return render_template('detect.html', pose=pose, issue_id=issue_id,
                           issue=issue, pose_index=pose_index,
                           total_poses=total_poses, next_pose=next_pose)


@app.route('/summary/<issue_id>')
def summary(issue_id):
    issue = YOGA_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    return render_template('summary.html', issue=issue, issue_id=issue_id)


@app.route('/api/daily-plan')
def api_daily_plan():
    return jsonify(get_daily_plan())


@app.route('/api/poses/<issue_id>')
def api_poses(issue_id):
    if issue_id not in YOGA_DATA:
        return jsonify({"error": "Not found"}), 404
    return jsonify(YOGA_DATA[issue_id])


@app.route('/api/pose/<issue_id>/<pose_id>')
def api_pose(issue_id, pose_id):
    issue = YOGA_DATA.get(issue_id)
    if not issue:
        return jsonify({"error": "Not found"}), 404
    pose = next((p for p in issue['poses'] if p['id'] == pose_id), None)
    if not pose:
        return jsonify({"error": "Pose not found"}), 404
    return jsonify(pose)


@app.route('/api/chatbot', methods=['POST'])
def chatbot():
    data    = request.get_json()
    message = data.get('message', '').strip()
    if not message:
        return jsonify({"response": "Please type a message! 🙏", "quick_actions": []})
    result  = nlp_chatbot(message)
    return jsonify(result)


# ═══════════════════════════════════════════════════════════
#  MODULE 1 — WOMEN SPECIAL
# ═══════════════════════════════════════════════════════════
WOMEN_DATA = {
    "pcos": {
        "title": "PCOS Relief",
        "icon": "🌸",
        "color": "#f472b6",
        "tagline": "Balance hormones & regulate your cycle naturally",
        "description": "Polycystic Ovary Syndrome affects 1 in 5 women. These yoga poses help regulate insulin, balance hormones, and reduce cyst formation through targeted abdominal and pelvic stimulation.",
        "precautions": [
            "Avoid inverted poses during menstruation",
            "Do not hold breath — breathe steadily throughout",
            "Stop if you feel pelvic pain or discomfort",
            "Consult your doctor before starting if severe PCOS"
        ],
        "routine": {"duration": "30 minutes daily", "best_time": "Morning on empty stomach", "frequency": "5 days per week"},
        "poses": [
            {
                "id": "w_butterfly", "name": "Butterfly Pose", "sanskrit": "Baddha Konasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Opens pelvic region", "Stimulates ovaries", "Improves blood flow to reproductive organs", "Reduces menstrual discomfort"],
                "steps": ["Sit with spine tall on your mat", "Bring the soles of both feet together", "Hold your feet with both hands", "Gently flap knees up and down like butterfly wings", "Hold still and breathe deeply into the pelvis"],
                "breathing": ["Inhale slowly through nose", "Exhale and relax knees lower"],
                "keyAngles": {"left_hip": 60, "right_hip": 60, "left_knee": 60, "right_knee": 60},
                "corrections": {"left_hip": "Sit tall, fold deeper from hips", "right_hip": "Sit tall, fold deeper from hips", "left_knee": "Let knee relax toward floor", "right_knee": "Let knee relax toward floor"},
                "precaution": "Avoid if you have a groin or knee injury"
            },
            {
                "id": "w_reclining_butterfly", "name": "Reclining Butterfly", "sanskrit": "Supta Baddha Konasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Deeply opens the pelvic floor", "Relaxes uterine muscles", "Reduces PCOS-related cramps", "Calms the nervous system"],
                "steps": ["Lie flat on your back", "Bring soles of feet together", "Let knees fall open to the sides", "Place arms beside body palms up", "Close eyes and breathe deeply"],
                "breathing": ["Inhale deeply into the belly", "Exhale and let body sink deeper"],
                "keyAngles": {"left_hip": 70, "right_hip": 70, "left_knee": 70, "right_knee": 70},
                "corrections": {"left_hip": "Let hips relax open", "right_hip": "Let hips relax open", "left_knee": "Let knee fall to side naturally", "right_knee": "Let knee fall to side naturally"},
                "precaution": "Use cushion under knees if hips are tight"
            },
            {
                "id": "w_cobra_pcos", "name": "Cobra Pose", "sanskrit": "Bhujangasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Stimulates abdominal organs", "Reduces insulin resistance", "Strengthens spine", "Boosts adrenal function"],
                "steps": ["Lie face down, legs extended", "Place hands under shoulders", "Press tops of feet into mat", "Inhale and lift chest off mat", "Keep elbows slightly bent, gaze forward"],
                "breathing": ["Inhale to rise up", "Exhale and hold the pose"],
                "keyAngles": {"left_elbow": 150, "right_elbow": 150, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {"left_elbow": "Keep elbows close to body", "right_elbow": "Keep elbows close to body", "left_shoulder": "Roll shoulders back", "right_shoulder": "Roll shoulders back"},
                "precaution": "Avoid if you have lower back injury"
            },
            {
                "id": "w_bridge_pcos", "name": "Bridge Pose", "sanskrit": "Setu Bandhasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Stimulates thyroid and pituitary glands", "Regulates hormonal secretion", "Strengthens pelvic floor muscles", "Improves circulation to ovaries"],
                "steps": ["Lie on back, knees bent, feet flat", "Arms beside body palms down", "Inhale and lift hips toward ceiling", "Clasp hands beneath your back", "Hold and breathe steadily"],
                "breathing": ["Inhale to lift", "Exhale and hold steady"],
                "keyAngles": {"left_knee": 90, "right_knee": 90, "left_hip": 135, "right_hip": 135},
                "corrections": {"left_knee": "Keep knees hip-width apart", "right_knee": "Keep knees hip-width apart", "left_hip": "Lift hips higher", "right_hip": "Lift hips higher"},
                "precaution": "Avoid during menstruation if uncomfortable"
            },
            {
                "id": "w_seated_forward_pcos", "name": "Seated Forward Bend", "sanskrit": "Paschimottanasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Massages reproductive organs", "Reduces anxiety and stress hormones", "Improves ovarian blood flow", "Calms the mind"],
                "steps": ["Sit with both legs extended forward", "Inhale and lengthen your spine", "Exhale and fold forward from your hips", "Reach toward your feet or ankles", "Hold and breathe into your lower back"],
                "breathing": ["Exhale to fold deeper", "Inhale to lengthen spine"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 170, "right_knee": 170},
                "corrections": {"left_hip": "Fold from hips not waist", "right_hip": "Fold from hips not waist", "left_knee": "Keep legs straight", "right_knee": "Keep legs straight"},
                "precaution": "Bend knees slightly if hamstrings are tight"
            },
            {
                "id": "w_child_pcos", "name": "Child's Pose", "sanskrit": "Balasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Relieves pelvic tension", "Reduces cortisol (stress hormone)", "Gentle abdominal massage", "Deeply calming and restorative"],
                "steps": ["Kneel on mat, big toes touching", "Sit back on your heels", "Extend arms forward on the mat", "Rest forehead gently on mat", "Breathe deeply into your back body"],
                "breathing": ["Inhale into the back body", "Exhale and melt deeper into floor"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 150, "right_knee": 150},
                "corrections": {"left_hip": "Sink hips back toward heels", "right_hip": "Sink hips back toward heels", "left_knee": "Spread knees wider for comfort", "right_knee": "Spread knees wider for comfort"},
                "precaution": "Use folded blanket between thighs and calves if needed"
            },
            {
                "id": "w_legs_up_pcos", "name": "Legs Up the Wall", "sanskrit": "Viparita Karani",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Reverses blood flow to pelvic organs", "Reduces ovarian cysts over time", "Deeply relaxing for hormonal system", "Lowers cortisol naturally"],
                "steps": ["Sit sideways close to a wall", "Swing legs up as you lie back", "Rest legs flat against the wall", "Arms open at sides, palms up", "Close eyes and breathe naturally"],
                "breathing": ["Breathe naturally and slowly", "Let the body fully relax"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Keep hips close to wall", "right_hip": "Keep hips close to wall", "left_knee": "Keep legs straight on wall", "right_knee": "Keep legs straight on wall"},
                "precaution": "Avoid during heavy menstrual flow"
            }
        ]
    },
    "period_pain": {
        "title": "Period Pain Relief",
        "icon": "🌺",
        "color": "#fb7185",
        "tagline": "Ease cramps and restore comfort naturally",
        "description": "Menstrual cramps affect up to 80% of women. These gentle restorative poses relax the uterine muscles, improve blood flow to the pelvis, and activate the parasympathetic nervous system to reduce pain.",
        "precautions": [
            "Avoid strong inversions (headstand, shoulder stand) during flow",
            "Skip deep twists on heavy flow days",
            "Move slowly and gently — never force any pose",
            "Rest in Child's Pose anytime you feel discomfort"
        ],
        "routine": {"duration": "20 minutes during cramps", "best_time": "Whenever cramps occur", "frequency": "As needed during cycle"},
        "poses": [
            {
                "id": "w_reclining_butterfly_period", "name": "Reclining Butterfly", "sanskrit": "Supta Baddha Konasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Immediate cramp relief", "Opens tight pelvic muscles", "Reduces lower abdominal tension", "Deeply soothing"],
                "steps": ["Lie flat on your back on mat", "Bring soles of feet together", "Let knees fall open naturally", "Place hands on belly or open arms wide", "Breathe deeply and let go completely"],
                "breathing": ["Inhale — belly rises", "Exhale — belly softens"],
                "keyAngles": {"left_hip": 70, "right_hip": 70, "left_knee": 70, "right_knee": 70},
                "corrections": {"left_hip": "Let hips relax completely", "right_hip": "Let hips relax completely", "left_knee": "Don't force knees down", "right_knee": "Don't force knees down"},
                "precaution": "Place pillow under knees if uncomfortable"
            },
            {
                "id": "w_child_period", "name": "Child's Pose", "sanskrit": "Balasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Stretches lower back (reduces referred pain)", "Gentle pressure on uterus eases cramps", "Activates rest-and-digest mode", "Immediate comfort pose"],
                "steps": ["Kneel with knees wide apart", "Big toes touching behind you", "Fold forward, extend arms ahead", "Forehead rests on mat", "Breathe deeply and hold"],
                "breathing": ["Inhale fully into back ribs", "Long slow exhale through mouth"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 150, "right_knee": 150},
                "corrections": {"left_hip": "Hips sink toward heels", "right_hip": "Hips sink toward heels", "left_knee": "Spread knees as wide as hips", "right_knee": "Spread knees as wide as hips"},
                "precaution": "Most women find this immediately soothing during cramps"
            },
            {
                "id": "w_seated_fwd_period", "name": "Seated Forward Bend", "sanskrit": "Paschimottanasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Stretches uterine ligaments", "Relieves lower back cramp pain", "Stimulates abdominal organs gently", "Reduces anxiety about pain"],
                "steps": ["Sit with legs extended forward", "Sit on folded blanket if needed", "Inhale and lengthen your spine tall", "Exhale and fold forward gently", "Hold shins, ankles, or feet"],
                "breathing": ["Inhale to lengthen", "Exhale to soften into the fold"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 170, "right_knee": 170},
                "corrections": {"left_hip": "Hinge from hips not waist", "right_hip": "Hinge from hips not waist", "left_knee": "Soft bend in knees is fine", "right_knee": "Soft bend in knees is fine"},
                "precaution": "Never force — go only as far as feels good"
            },
            {
                "id": "w_cat_cow_period", "name": "Cat-Cow Flow", "sanskrit": "Marjaryasana-Bitilasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Massages uterus gently with movement", "Improves pelvic circulation", "Releases lower back tension", "Moving meditation for pain"],
                "steps": ["Start on hands and knees (tabletop)", "Wrists under shoulders, knees under hips", "Inhale: drop belly, lift chest (Cow)", "Exhale: round spine upward (Cat)", "Flow slowly with your breath"],
                "breathing": ["Inhale into Cow position", "Exhale into Cat position"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 90, "right_knee": 90},
                "corrections": {"left_hip": "Keep hips over knees", "right_hip": "Keep hips over knees", "left_knee": "Knee directly under hip", "right_knee": "Knee directly under hip"},
                "precaution": "Move at your own pace — slow is better"
            },
            {
                "id": "w_twisted_child", "name": "Twisted Child's Pose", "sanskrit": "Parivrtta Balasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Releases tension on one side at a time", "Gentle spinal twist aids digestion", "Reduces one-sided cramp pain", "Opens hip and lower back"],
                "steps": ["Start in Child's Pose, arms forward", "Slide right arm under left arm", "Rest right shoulder on mat", "Look to the left", "Hold then repeat other side"],
                "breathing": ["Inhale to prepare", "Exhale into the twist"],
                "keyAngles": {"left_shoulder": 90, "right_shoulder": 90, "left_hip": 45, "right_hip": 45},
                "corrections": {"left_shoulder": "Keep shoulder relaxed on mat", "right_shoulder": "Keep shoulder relaxed on mat", "left_hip": "Let hips stay heavy", "right_hip": "Let hips stay heavy"},
                "precaution": "Very gentle twist — do not force rotation"
            },
            {
                "id": "w_corpse_period", "name": "Corpse Pose", "sanskrit": "Savasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Complete nervous system reset", "Pain perception reduces in deep relaxation", "Integrates all previous poses", "Restores energy"],
                "steps": ["Lie flat on your back", "Feet slightly apart, arms open", "Palms facing up toward ceiling", "Close eyes completely", "Let body be completely still and heavy"],
                "breathing": ["Breathe naturally, no control", "Let breath slow on its own"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Let legs fall open naturally", "right_hip": "Let legs fall open naturally", "left_knee": "Don't tense the legs", "right_knee": "Don't tense the legs"},
                "precaution": "Use eye pillow or blanket for extra comfort"
            },
            {
                "id": "w_knee_chest", "name": "Knees to Chest", "sanskrit": "Apanasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Direct cramp relief through compression", "Releases lower back", "Stimulates downward energy flow", "Reduces bloating and gas"],
                "steps": ["Lie on your back", "Hug both knees to your chest", "Rock gently side to side", "You can also circle knees slowly", "Hold and breathe into lower back"],
                "breathing": ["Exhale and hug knees tighter", "Inhale to release slightly"],
                "keyAngles": {"left_hip": 60, "right_hip": 60, "left_knee": 60, "right_knee": 60},
                "corrections": {"left_hip": "Draw knees toward chest not face", "right_hip": "Draw knees toward chest not face", "left_knee": "Relax the leg completely", "right_knee": "Relax the leg completely"},
                "precaution": "Most effective pose for immediate lower abdominal cramp relief"
            }
        ]
    },
    "hormonal_balance": {
        "title": "Hormonal Balance",
        "icon": "⚖️",
        "color": "#a78bfa",
        "tagline": "Nourish your endocrine system and restore equilibrium",
        "description": "Hormonal imbalances affect mood, weight, skin, hair, and energy. These poses stimulate the thyroid, adrenal, and pituitary glands while reducing cortisol — the root cause of most hormonal disorders.",
        "precautions": [
            "Avoid strong inversions during menstruation",
            "Move slowly into backbends — never force",
            "Breathe steadily throughout all poses",
            "Practice consistently for at least 21 days to see results"
        ],
        "routine": {"duration": "35 minutes daily", "best_time": "Morning 6–8 AM", "frequency": "Daily"},
        "poses": [
            {
                "id": "w_shoulder_stand_hb", "name": "Shoulder Stand", "sanskrit": "Sarvangasana",
                "duration": 15, "difficulty": "Intermediate",
                "benefits": ["Directly stimulates thyroid and parathyroid glands", "Regulates metabolic hormones", "Reverses blood flow to brain", "Reduces hormonal anxiety"],
                "steps": ["Lie on back, arms beside body", "Lift legs and hips off the ground", "Support lower back with your hands", "Extend legs straight toward ceiling", "Hold with steady, slow breathing"],
                "breathing": ["Breathe slowly and steadily", "Do not hold breath"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Keep hips directly over shoulders", "right_hip": "Keep hips directly over shoulders", "left_knee": "Keep legs straight and together", "right_knee": "Keep legs straight and together"},
                "precaution": "Avoid during menstruation and if you have neck issues"
            },
            {
                "id": "w_fish_hb", "name": "Fish Pose", "sanskrit": "Matsyasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Counter-pose for shoulder stand", "Stimulates thyroid and parathyroid", "Opens chest for better oxygenation", "Reduces hormonal anxiety"],
                "steps": ["Lie on your back, legs extended", "Place hands under hips palms down", "Inhale and lift chest off floor", "Tilt head back, crown touches mat lightly", "Breathe deeply into the chest"],
                "breathing": ["Inhale to open chest wider", "Exhale slowly and fully"],
                "keyAngles": {"left_elbow": 170, "right_elbow": 170, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {"left_elbow": "Keep arms straight under body", "right_elbow": "Keep arms straight under body", "left_shoulder": "Lift chest as high as comfortable", "right_shoulder": "Lift chest as high as comfortable"},
                "precaution": "Support neck with folded blanket if uncomfortable"
            },
            {
                "id": "w_camel_hb", "name": "Camel Pose", "sanskrit": "Ustrasana",
                "duration": 12, "difficulty": "Intermediate",
                "benefits": ["Stimulates thyroid gland powerfully", "Opens chest for deep breathing", "Stretches abdominal organs", "Boosts energy and mood"],
                "steps": ["Kneel with hips over knees", "Place hands on lower back for support", "Inhale and lift chest toward ceiling", "Reach back and hold heels", "Let head drop back gently"],
                "breathing": ["Inhale to open the chest", "Exhale and deepen the backbend"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 90, "right_knee": 90},
                "corrections": {"left_hip": "Push hips forward over knees", "right_hip": "Push hips forward over knees", "left_knee": "Keep knees hip-width apart", "right_knee": "Keep knees hip-width apart"},
                "precaution": "Come out slowly — sit in Child's Pose after"
            },
            {
                "id": "w_bow_hb", "name": "Bow Pose", "sanskrit": "Dhanurasana",
                "duration": 12, "difficulty": "Intermediate",
                "benefits": ["Massages all abdominal endocrine organs", "Stimulates adrenal glands", "Improves hormonal metabolism", "Energizes the entire body"],
                "steps": ["Lie face down, arms at sides", "Bend knees and grab both ankles", "Inhale and lift chest and thighs off mat", "Rock gently forward and back on belly", "Hold and breathe through the chest"],
                "breathing": ["Inhale to lift higher", "Exhale and hold"],
                "keyAngles": {"left_knee": 90, "right_knee": 90, "left_shoulder": 90, "right_shoulder": 90},
                "corrections": {"left_knee": "Keep knees hip-width", "right_knee": "Keep knees hip-width", "left_shoulder": "Roll shoulders back and down", "right_shoulder": "Roll shoulders back and down"},
                "precaution": "Avoid if you have abdominal surgery or injury"
            },
            {
                "id": "w_butterfly_hb", "name": "Butterfly Pose", "sanskrit": "Baddha Konasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Stimulates ovarian and uterine blood flow", "Balances reproductive hormones", "Opens pelvic floor", "Calming and grounding"],
                "steps": ["Sit with spine tall", "Bring soles of feet together", "Hold your feet with both hands", "Gently flap knees up and down", "Hold still and breathe into pelvis"],
                "breathing": ["Inhale and sit taller", "Exhale and relax deeper"],
                "keyAngles": {"left_hip": 60, "right_hip": 60, "left_knee": 60, "right_knee": 60},
                "corrections": {"left_hip": "Sit on sitting bones, not tailbone", "right_hip": "Sit on sitting bones, not tailbone", "left_knee": "Let knee fall naturally", "right_knee": "Let knee fall naturally"},
                "precaution": "Place cushion under knees if hips are very tight"
            },
            {
                "id": "w_seated_twist_hb", "name": "Seated Spinal Twist", "sanskrit": "Ardha Matsyendrasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Detoxifies liver and kidneys", "Stimulates hormonal organs", "Improves adrenal function", "Releases spinal tension"],
                "steps": ["Sit with legs extended forward", "Bend right knee, foot beside left knee", "Left arm hooks outside right knee", "Right hand behind you for support", "Twist right and gaze over shoulder"],
                "breathing": ["Inhale to sit taller", "Exhale to twist deeper"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 170, "right_knee": 90},
                "corrections": {"left_hip": "Keep both hips on the floor", "right_hip": "Keep both hips on the floor", "left_knee": "Keep straight leg active", "right_knee": "Foot flat on floor"},
                "precaution": "Hold each side 30–60 seconds, always do both sides"
            },
            {
                "id": "w_legs_up_hb", "name": "Legs Up the Wall", "sanskrit": "Viparita Karani",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Reduces cortisol rapidly", "Restores hormonal equilibrium", "Deeply calming for endocrine system", "Improves sleep for hormonal health"],
                "steps": ["Sit sideways close to a wall", "Swing legs up as you lie back", "Rest legs flat against the wall", "Arms open at sides palms up", "Close eyes and breathe naturally"],
                "breathing": ["Breathe naturally", "Let body completely let go"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Keep hips close to wall", "right_hip": "Keep hips close to wall", "left_knee": "Legs can be slightly bent", "right_knee": "Legs can be slightly bent"},
                "precaution": "Avoid during heavy menstrual flow"
            }
        ]
    },
    "thyroid": {
        "title": "Thyroid Support",
        "icon": "🦋",
        "color": "#34d399",
        "tagline": "Activate your thyroid gland and boost metabolism",
        "description": "Both hypothyroidism and hyperthyroidism respond well to targeted yoga. These poses compress and release the thyroid gland, improving circulation and stimulating healthy hormonal output from the neck region.",
        "precautions": [
            "Consult your doctor if on thyroid medication",
            "For hyperthyroidism — avoid overly stimulating poses",
            "Never hold breath in inversions",
            "Come out of neck poses slowly"
        ],
        "routine": {"duration": "30 minutes daily", "best_time": "Morning on empty stomach", "frequency": "Daily for best results"},
        "poses": [
            {
                "id": "w_shoulder_stand_thy", "name": "Shoulder Stand", "sanskrit": "Sarvangasana",
                "duration": 15, "difficulty": "Intermediate",
                "benefits": ["Most powerful thyroid-activating pose", "Compression then release stimulates gland", "Regulates T3 and T4 production", "Improves metabolism"],
                "steps": ["Lie on back, arms beside body", "Lift legs and hips off the ground", "Support lower back with hands", "Extend legs straight toward ceiling", "Hold with steady breathing"],
                "breathing": ["Breathe slowly and steadily", "Never hold breath in this pose"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Hips stacked directly over shoulders", "right_hip": "Hips stacked directly over shoulders", "left_knee": "Legs straight and together", "right_knee": "Legs straight and together"},
                "precaution": "Avoid if you have neck, shoulder, or high blood pressure issues"
            },
            {
                "id": "w_plow_thy", "name": "Plow Pose", "sanskrit": "Halasana",
                "duration": 12, "difficulty": "Intermediate",
                "benefits": ["Compresses thyroid maximally", "Stimulates parathyroid glands", "Reduces thyroid inflammation", "Calms overactive thyroid"],
                "steps": ["Lie on back, lift legs over head", "Lower feet toward floor behind your head", "Support back with your hands", "Keep legs straight throughout", "Hold and breathe steadily"],
                "breathing": ["Breathe slowly", "Do not hold breath"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 170, "right_knee": 170},
                "corrections": {"left_hip": "Keep hips over shoulders", "right_hip": "Keep hips over shoulders", "left_knee": "Keep legs as straight as possible", "right_knee": "Keep legs as straight as possible"},
                "precaution": "Use blanket under shoulders for comfort"
            },
            {
                "id": "w_fish_thy", "name": "Fish Pose", "sanskrit": "Matsyasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Counter-pose — releases thyroid after compression", "Stretches anterior neck (thyroid area)", "Opens respiratory system", "Balances thyroid stimulation"],
                "steps": ["Lie on back, legs extended", "Place hands under hips palms down", "Inhale and arch your chest upward", "Tilt head back, crown lightly touches mat", "Breathe deeply into chest"],
                "breathing": ["Inhale to open and arch", "Exhale slowly and fully"],
                "keyAngles": {"left_elbow": 170, "right_elbow": 170, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {"left_elbow": "Arms straight under body", "right_elbow": "Arms straight under body", "left_shoulder": "Lift chest as high as comfortable", "right_shoulder": "Lift chest as high as comfortable"},
                "precaution": "Always do fish pose after shoulder stand as counter-pose"
            },
            {
                "id": "w_camel_thy", "name": "Camel Pose", "sanskrit": "Ustrasana",
                "duration": 12, "difficulty": "Intermediate",
                "benefits": ["Stretches the entire front of neck and throat", "Stimulates thyroid through extension", "Opens chest for better breathing", "Energizes low-thyroid condition"],
                "steps": ["Kneel, hips over knees", "Hands on lower back for support", "Inhale and lift chest to ceiling", "Reach hands back to heels", "Let head drop back gently"],
                "breathing": ["Inhale to lift the chest", "Exhale and deepen"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 90, "right_knee": 90},
                "corrections": {"left_hip": "Push hips forward over knees", "right_hip": "Push hips forward over knees", "left_knee": "Hip-width apart", "right_knee": "Hip-width apart"},
                "precaution": "Come out slowly and rest in Child's Pose"
            },
            {
                "id": "w_lion_thy", "name": "Lion Pose", "sanskrit": "Simhasana",
                "duration": 10, "difficulty": "Beginner",
                "benefits": ["Directly exercises throat muscles and thyroid", "Increases blood flow to thyroid region", "Reduces throat tension", "Stimulates vagus nerve"],
                "steps": ["Sit in easy pose or kneeling", "Place hands on knees fingers spread", "Inhale deeply through nose", "Exhale: open mouth wide, stick tongue out", "Roar! Eyes wide, gaze up at forehead"],
                "breathing": ["Inhale through nose", "Exhale forcefully through open mouth"],
                "keyAngles": {"left_shoulder": 45, "right_shoulder": 45, "left_elbow": 160, "right_elbow": 160},
                "corrections": {"left_shoulder": "Relax shoulders down from ears", "right_shoulder": "Relax shoulders down from ears", "left_elbow": "Arms straight on knees", "right_elbow": "Arms straight on knees"},
                "precaution": "Do 5–7 rounds, rest between each"
            },
            {
                "id": "w_cobra_thy", "name": "Cobra Pose", "sanskrit": "Bhujangasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Stretches throat and thyroid area", "Stimulates adrenal glands", "Improves spinal health", "Boosts metabolism"],
                "steps": ["Lie face down, legs extended", "Place hands under shoulders", "Press tops of feet into mat", "Inhale and lift chest off mat", "Keep slight bend in elbows, gaze forward"],
                "breathing": ["Inhale to rise", "Exhale and hold the pose"],
                "keyAngles": {"left_elbow": 150, "right_elbow": 150, "left_shoulder": 45, "right_shoulder": 45},
                "corrections": {"left_elbow": "Keep elbows close to body", "right_elbow": "Keep elbows close to body", "left_shoulder": "Shoulders back and down", "right_shoulder": "Shoulders back and down"},
                "precaution": "Avoid if lower back pain is present"
            },
            {
                "id": "w_bridge_thy", "name": "Bridge Pose", "sanskrit": "Setu Bandhasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Stimulates thyroid through neck position", "Strengthens back and glutes", "Improves circulation to gland", "Balances energy levels"],
                "steps": ["Lie on back, knees bent, feet flat", "Arms beside body palms down", "Inhale and lift hips toward ceiling", "Chin naturally tucks toward chest", "Hold and breathe steadily"],
                "breathing": ["Inhale to lift", "Exhale and hold"],
                "keyAngles": {"left_knee": 90, "right_knee": 90, "left_hip": 135, "right_hip": 135},
                "corrections": {"left_knee": "Knees hip-width apart", "right_knee": "Knees hip-width apart", "left_hip": "Lift hips as high as comfortable", "right_hip": "Lift hips as high as comfortable"},
                "precaution": "Chin naturally presses into chest — this is correct"
            }
        ]
    },
    "menopause": {
        "title": "Menopause Support",
        "icon": "🌙",
        "color": "#fbbf24",
        "tagline": "Ease symptoms and embrace this powerful transition",
        "description": "Menopause brings hormonal shifts that affect sleep, mood, bone density, and energy. These poses strengthen bones, regulate temperature, calm mood swings, and restore a sense of groundedness and vitality.",
        "precautions": [
            "Avoid hot yoga or heated rooms (worsens hot flashes)",
            "Use props freely — blocks, straps, bolsters",
            "Move at your own pace — rest when needed",
            "Balance poses near a wall until stability improves"
        ],
        "routine": {"duration": "40 minutes daily", "best_time": "Morning or early evening", "frequency": "Daily"},
        "poses": [
            {
                "id": "w_tree_menopause", "name": "Tree Pose", "sanskrit": "Vrksasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Builds bone density in hip and leg", "Improves balance (reduces fall risk)", "Strengthens ankles and knees", "Builds concentration and calm"],
                "steps": ["Stand tall, feet hip-width apart", "Shift weight onto your left foot", "Place right foot on left inner thigh or calf", "Bring palms together at heart center", "Find a focal point and hold steady"],
                "breathing": ["Breathe steadily", "Find stillness with the breath"],
                "keyAngles": {"left_knee": 175, "right_knee": 90, "left_hip": 170, "right_hip": 90},
                "corrections": {"left_knee": "Standing leg strong and straight", "right_knee": "Bent knee points to side", "left_hip": "Keep standing hip neutral", "right_hip": "Open hip to the side"},
                "precaution": "Practice near a wall until balance improves"
            },
            {
                "id": "w_warrior2_menopause", "name": "Warrior II", "sanskrit": "Virabhadrasana II",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Strengthens legs and core", "Builds bone density in hips", "Boosts confidence and strength", "Reduces fatigue and mood swings"],
                "steps": ["Stand wide, right foot out 90 degrees", "Bend right knee directly over ankle", "Extend arms parallel to floor", "Gaze over right fingertips", "Keep torso upright and strong"],
                "breathing": ["Inhale deeply", "Exhale and sink lower"],
                "keyAngles": {"left_knee": 175, "right_knee": 90, "left_hip": 90, "right_hip": 90},
                "corrections": {"left_knee": "Keep back leg straight", "right_knee": "Bend to 90 degrees", "left_hip": "Square hips to the side", "right_hip": "Square hips to the side"},
                "precaution": "Hold for shorter time if knees are sensitive"
            },
            {
                "id": "w_reclining_butterfly_men", "name": "Reclining Butterfly", "sanskrit": "Supta Baddha Konasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Cools hot flashes immediately", "Opens hips and groin", "Deeply calming for mood swings", "Reduces anxiety and irritability"],
                "steps": ["Lie flat on your back", "Bring soles of feet together", "Let knees fall open to sides", "Arms open, palms facing up", "Close eyes and breathe deeply"],
                "breathing": ["Breathe naturally", "Let each exhale be longer than inhale"],
                "keyAngles": {"left_hip": 70, "right_hip": 70, "left_knee": 70, "right_knee": 70},
                "corrections": {"left_hip": "Completely relax the hips", "right_hip": "Completely relax the hips", "left_knee": "Don't force knees down", "right_knee": "Don't force knees down"},
                "precaution": "Place cushion under knees for comfort"
            },
            {
                "id": "w_legs_up_men", "name": "Legs Up the Wall", "sanskrit": "Viparita Karani",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Reduces hot flashes and night sweats", "Calms the nervous system deeply", "Improves sleep quality", "Relieves swollen ankles and fatigue"],
                "steps": ["Sit sideways close to a wall", "Swing legs up as you lie back", "Rest legs flat against the wall", "Arms open at sides, palms up", "Close eyes and breathe naturally"],
                "breathing": ["Let breath slow naturally", "No controlling the breath"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Hips close to wall", "right_hip": "Hips close to wall", "left_knee": "Legs can soften slightly", "right_knee": "Legs can soften slightly"},
                "precaution": "Ideal before sleep to reduce night sweats"
            },
            {
                "id": "w_cat_cow_men", "name": "Cat-Cow Flow", "sanskrit": "Marjaryasana-Bitilasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Maintains spinal flexibility with age", "Reduces stiffness and joint pain", "Gentle wake-up for the spine", "Improves mood through movement"],
                "steps": ["Start on hands and knees", "Wrists under shoulders, knees under hips", "Inhale: drop belly, lift chest (Cow)", "Exhale: round spine upward (Cat)", "Flow slowly and continuously"],
                "breathing": ["Inhale into Cow", "Exhale into Cat"],
                "keyAngles": {"left_hip": 90, "right_hip": 90, "left_knee": 90, "right_knee": 90},
                "corrections": {"left_hip": "Hips over knees", "right_hip": "Hips over knees", "left_knee": "Knee under hip", "right_knee": "Knee under hip"},
                "precaution": "Perfect morning pose — do 10 slow rounds on waking"
            },
            {
                "id": "w_seated_fwd_men", "name": "Seated Forward Bend", "sanskrit": "Paschimottanasana",
                "duration": 12, "difficulty": "Beginner",
                "benefits": ["Calms anxiety and mood swings", "Stretches entire back body", "Stimulates ovaries gently", "Reduces menopausal fatigue"],
                "steps": ["Sit with legs extended forward", "Inhale and lengthen your spine", "Exhale and fold forward from hips", "Hold feet, shins, or use a strap", "Hold and breathe slowly"],
                "breathing": ["Exhale to fold deeper", "Inhale to lengthen"],
                "keyAngles": {"left_hip": 45, "right_hip": 45, "left_knee": 170, "right_knee": 170},
                "corrections": {"left_hip": "Fold from hips not waist", "right_hip": "Fold from hips not waist", "left_knee": "Soft bend is fine", "right_knee": "Soft bend is fine"},
                "precaution": "Use strap around feet if you cannot reach"
            },
            {
                "id": "w_corpse_men", "name": "Corpse Pose", "sanskrit": "Savasana",
                "duration": 15, "difficulty": "Beginner",
                "benefits": ["Deeply restores the nervous system", "Reduces hot flash frequency", "Improves sleep onset", "Integrates all yoga benefits"],
                "steps": ["Lie flat on your back", "Feet slightly apart, arms open", "Palms facing up, eyes closed", "Consciously relax every body part", "Breathe naturally and let go"],
                "breathing": ["Breathe naturally", "No control — just observe"],
                "keyAngles": {"left_hip": 170, "right_hip": 170, "left_knee": 175, "right_knee": 175},
                "corrections": {"left_hip": "Legs fall open naturally", "right_hip": "Legs fall open naturally", "left_knee": "No tension in the legs", "right_knee": "No tension in the legs"},
                "precaution": "Cover with blanket if you feel cold — 10 minutes minimum"
            }
        ]
    }
}

DIET_DATA = {
    "back_pain": {
        "title": "Back Pain Relief Diet",
        "icon": "🦴",
        "color": "#E8A87C",
        "goal": "Reduce inflammation in spine and strengthen bone density",
        "daily_water": "3–3.5 litres",
        "foods_to_eat": [
            "Turmeric (curcumin reduces spinal inflammation)",
            "Salmon & fatty fish (omega-3 anti-inflammatory)",
            "Leafy greens — spinach, kale (magnesium for muscles)",
            "Dairy or calcium-fortified foods (bone strength)",
            "Walnuts and flaxseeds (omega-3)",
            "Ginger (natural COX-2 inhibitor)",
            "Berries (antioxidants reduce nerve inflammation)",
            "Eggs (vitamin D and B12 for nerve health)",
            "Sweet potato (anti-inflammatory beta-carotene)",
            "Green tea (EGCG reduces inflammatory cytokines)"
        ],
        "foods_to_avoid": [
            "Processed foods and refined sugar (spike inflammation)",
            "White bread and refined carbs",
            "Red meat (arachidonic acid worsens inflammation)",
            "Alcohol (dehydrates spinal discs)",
            "Fried foods (trans fats increase pain signals)",
            "Excessive salt (causes water retention, muscle tension)",
            "Carbonated drinks (leach calcium from bones)"
        ],
        "meals": {
            "breakfast": {
                "name": "Anti-Inflammatory Power Bowl",
                "foods": ["Turmeric golden milk oats", "1 banana", "Handful of walnuts", "1 boiled egg"],
                "tip": "Add ½ tsp turmeric + black pepper to oats — pepper increases curcumin absorption by 2000%"
            },
            "mid_morning": {
                "name": "Bone Builder Snack",
                "foods": ["1 glass warm milk with turmeric", "4–5 almonds", "1 small apple"]
            },
            "lunch": {
                "name": "Spine-Support Thali",
                "foods": ["Brown rice or 2 rotis", "Dal or rajma (protein for muscle repair)", "Palak sabzi (magnesium)", "Curd (calcium + probiotics)", "Salad with lemon dressing"],
                "tip": "Eat slowly and avoid hunching over your plate — posture at meals matters for back"
            },
            "evening_snack": {
                "name": "Recovery Snack",
                "foods": ["Green tea", "Mixed seeds (pumpkin, sunflower, flax)", "2–3 dates"]
            },
            "dinner": {
                "name": "Light Recovery Dinner",
                "foods": ["Grilled salmon or paneer (2–3 hrs before bed)", "Steamed vegetables with olive oil", "1 cup warm ginger water after meal"],
                "tip": "Avoid eating within 2 hours of sleep — inflammation peaks during digestion"
            }
        },
        "lifestyle_tips": [
            "Sleep on a medium-firm mattress — soft mattresses worsen disc compression",
            "Never sit for more than 45 minutes — stand and walk for 5 minutes",
            "Use a lumbar support pillow when working at desk",
            "Vitamin D supplement: 1000–2000 IU daily (deficiency = chronic back pain)",
            "Magnesium glycinate before bed reduces muscle spasms",
            "Cold/hot therapy: cold first 48 hrs for acute pain, heat after"
        ]
    },
    "hair_problems": {
        "title": "Hair Health Diet",
        "icon": "💆",
        "color": "#85C1E9",
        "goal": "Nourish hair follicles from inside out and reduce hair fall",
        "daily_water": "2.5–3 litres",
        "foods_to_eat": [
            "Eggs (biotin + protein — building blocks of hair)",
            "Spinach and methi leaves (iron, folate, vitamins A & C)",
            "Amla/Indian gooseberry (highest vitamin C, stimulates follicles)",
            "Nuts — almonds, walnuts (vitamin E + omega-3)",
            "Lentils and legumes (iron + zinc + protein)",
            "Sweet potato (beta-carotene → vitamin A for scalp sebum)",
            "Sunflower seeds (vitamin E — prevents oxidative stress on follicles)",
            "Berries (antioxidants protect follicles from damage)",
            "Avocado (healthy fats + vitamin E)",
            "Oysters or pumpkin seeds (zinc — critical for hair growth)"
        ],
        "foods_to_avoid": [
            "Sugar and refined carbs (spike DHT hormone causing hair fall)",
            "Mercury-high fish — tuna, swordfish (causes hair loss)",
            "Alcohol (blocks zinc and folate absorption)",
            "Diet foods with artificial sweeteners",
            "Crash diets (shock the follicle cycle into shedding phase)",
            "Excess vitamin A supplements (overdose causes hair loss)",
            "Junk food and deep-fried items (increase DHT)"
        ],
        "meals": {
            "breakfast": {
                "name": "Follicle-Fuel Breakfast",
                "foods": ["2–3 eggs any style", "Whole grain toast with avocado", "Amla juice or 1 fresh amla", "Green tea"],
                "tip": "Eat protein within 30 minutes of waking — this is when follicles are most receptive to nutrients"
            },
            "mid_morning": {
                "name": "Hair Growth Snack",
                "foods": ["Mixed nuts (10 almonds + 5 walnuts)", "1 seasonal fruit", "Pumpkin seeds (1 tbsp)"]
            },
            "lunch": {
                "name": "Iron + Protein Power Lunch",
                "foods": ["Methi or palak dal", "2 rotis or brown rice", "Sprouted salad (moong, chana)", "Curd with seeds"],
                "tip": "Eat vitamin C with iron-rich foods — lemon on dal increases iron absorption by 3x"
            },
            "evening_snack": {
                "name": "Scalp Nourisher",
                "foods": ["Coconut water (electrolytes for scalp hydration)", "Handful of berries", "Sunflower seeds"]
            },
            "dinner": {
                "name": "Overnight Hair Repair Dinner",
                "foods": ["Grilled fish or paneer or tofu", "Sauteed spinach with garlic", "1 small sweet potato", "Warm water with amla powder"],
                "tip": "Hair repair happens during sleep — eat zinc and protein at dinner for overnight follicle repair"
            }
        },
        "lifestyle_tips": [
            "Biotin supplement: 5000–10000 mcg daily if severely deficient",
            "Iron check: get ferritin tested — below 40 ng/mL causes hair fall",
            "Oil scalp with warm coconut + castor oil weekly (leave 2 hours)",
            "Reduce heat styling to maximum 2x per week",
            "Sleep on silk pillowcase — reduces friction breakage",
            "Manage stress aggressively — cortisol is the #1 hair fall trigger",
            "Do the Balayam nail rubbing exercise from your yoga session daily"
        ]
    },
    "skin_issues": {
        "title": "Skin Glow Diet",
        "icon": "✨",
        "color": "#A9DFBF",
        "goal": "Detoxify from within, reduce inflammation and boost collagen",
        "daily_water": "3–4 litres",
        "foods_to_eat": [
            "Tomatoes (lycopene — natural UV protection + collagen)",
            "Broccoli (vitamin C + K + lutein for glowing skin)",
            "Dark chocolate 70%+ (flavonoids improve skin density)",
            "Green tea (EGCG reduces acne and redness)",
            "Avocado (healthy fats keep skin supple and moisturized)",
            "Walnuts (omega-3 + zinc + vitamin E — complete skin food)",
            "Red and yellow peppers (beta-carotene + vitamin C)",
            "Sunflower seeds (vitamin E — protects cell membranes)",
            "Flaxseeds (omega-3 reduces skin inflammation)",
            "Bone broth or collagen-rich foods (natural collagen source)"
        ],
        "foods_to_avoid": [
            "Sugar and high-GI foods (glycation destroys collagen)",
            "Dairy (for acne-prone skin — dairy spikes IGF-1 hormone)",
            "Alcohol (dehydrates skin, causes broken capillaries)",
            "Refined flour (spikes blood sugar → skin inflammation)",
            "Processed meats (AGEs accelerate skin aging)",
            "Excess sodium (causes puffiness and dullness)",
            "Vegetable oils high in omega-6 (sunflower, corn oil)"
        ],
        "meals": {
            "breakfast": {
                "name": "Glow-Starter Breakfast",
                "foods": ["Smoothie: spinach + mango + flaxseed + coconut water", "Or: overnight oats with berries and chia seeds", "Green tea or warm lemon water"],
                "tip": "Start day with warm lemon water — flushes liver and gives instant skin glow"
            },
            "mid_morning": {
                "name": "Collagen Snack",
                "foods": ["1 orange or kiwi (vitamin C boosts collagen)", "Small handful of walnuts", "1 square dark chocolate 70%+"]
            },
            "lunch": {
                "name": "Anti-Acne Power Plate",
                "foods": ["Quinoa or brown rice", "Dal or chickpeas (zinc for skin repair)", "Mixed vegetable sabzi with turmeric", "Tomato-cucumber raita", "Salad with lemon + olive oil"],
                "tip": "Eat the rainbow — each colour vegetable has different skin-protective phytonutrients"
            },
            "evening_snack": {
                "name": "Skin Detox Tea",
                "foods": ["Green tea or spearmint tea (reduces androgens → less acne)", "A few almonds", "Small piece of dark chocolate"]
            },
            "dinner": {
                "name": "Overnight Skin Repair Dinner",
                "foods": ["Grilled fish (omega-3) or tofu", "Roasted broccoli and peppers", "Sweet potato", "Warm turmeric milk before bed"],
                "tip": "Skin regenerates between 10 PM – 2 AM — go to sleep by 10 PM for best results"
            }
        },
        "lifestyle_tips": [
            "Apply sunscreen SPF 30+ every day — sun damage is #1 cause of aging",
            "Remove makeup before sleeping — every night without fail",
            "Change pillowcase weekly — bacteria accumulates and causes acne",
            "Exercise increases blood flow and gives natural glow — your yoga session counts!",
            "Vitamin C serum + SPF is the most evidence-backed skincare routine",
            "Spearmint tea: 2 cups daily reduces hormonal acne by 25% (clinical study)",
            "Gut health = skin health: eat probiotics (curd, kimchi, kombucha) daily"
        ]
    },
    "stress_anxiety": {
        "title": "Stress & Anxiety Diet",
        "icon": "🧘",
        "color": "#D7BDE2",
        "goal": "Nourish the nervous system and lower cortisol naturally",
        "daily_water": "2.5–3 litres",
        "foods_to_eat": [
            "Dark chocolate 70%+ (reduces cortisol + boosts serotonin)",
            "Ashwagandha (adaptogen — clinically proven to reduce cortisol 30%)",
            "Fatty fish (omega-3 reduces inflammation in brain)",
            "Chamomile tea (apigenin binds GABA receptors — natural anxiety relief)",
            "Pumpkin seeds (magnesium + zinc — both depleted by stress)",
            "Bananas (tryptophan → serotonin → mood elevation)",
            "Yogurt/curd (probiotics improve gut-brain axis)",
            "Blueberries (anthocyanins protect brain from stress damage)",
            "Almonds (vitamin E + B2 — depleted during chronic stress)",
            "Turmeric (curcumin as effective as Prozac in some studies)"
        ],
        "foods_to_avoid": [
            "Caffeine after 2 PM (blocks adenosine — worsens anxiety and sleep)",
            "Alcohol (disrupts REM sleep, worsens anxiety next day)",
            "Sugar (blood sugar crashes cause panic-like symptoms)",
            "Energy drinks (caffeine + sugar + additives = anxiety spike)",
            "Skipping meals (hypoglycemia triggers cortisol and anxiety)",
            "Refined carbs (insulin spike and crash = mood rollercoaster)",
            "Excess sodium (raises blood pressure, worsens stress response)"
        ],
        "meals": {
            "breakfast": {
                "name": "Calm-Start Breakfast",
                "foods": ["Banana smoothie with almond milk and ashwagandha powder", "Whole grain toast with almond butter", "Chamomile or tulsi tea"],
                "tip": "Never skip breakfast — hypoglycemia directly triggers cortisol and worsens anxiety"
            },
            "mid_morning": {
                "name": "Mood-Booster Snack",
                "foods": ["1 banana", "Small handful of pumpkin seeds", "Warm ginger-lemon water"]
            },
            "lunch": {
                "name": "Serotonin-Boost Lunch",
                "foods": ["Brown rice (complex carbs raise tryptophan uptake)", "Dal tadka with ghee (healthy fat improves mood)", "Curd (probiotics for gut-brain axis)", "Steamed vegetables", "Salad"],
                "tip": "Eat lunch away from screens — mindful eating reduces cortisol by 15%"
            },
            "evening_snack": {
                "name": "Evening De-Stress Ritual",
                "foods": ["Chamomile or ashwagandha tea", "Dark chocolate (1–2 squares)", "Mixed nuts"]
            },
            "dinner": {
                "name": "Sleep & Recovery Dinner",
                "foods": ["Salmon or eggs or tofu (tryptophan for melatonin)", "Spinach sabzi (magnesium for sleep)", "Light carbs — roti or rice", "Warm turmeric milk with ashwagandha 30 min before bed"],
                "tip": "Eat dinner by 7:30 PM — late eating disrupts cortisol rhythm and worsens anxiety"
            }
        },
        "lifestyle_tips": [
            "Morning sunlight: 10–15 minutes within 1 hour of waking resets cortisol rhythm",
            "4-7-8 breathing before meals: activates parasympathetic, reduces cortisol",
            "Magnesium glycinate 400mg before bed: natural anxiety and sleep supplement",
            "Phone in another room 1 hour before bed — blue light disrupts melatonin",
            "Journal 3 gratitudes each night — rewires brain toward positive stress response",
            "Ashwagandha KSM-66: 600mg daily for 60 days reduces cortisol by 30% (clinical)",
            "Cold water face splash when anxious — triggers dive reflex, instant calm"
        ]
    },
    "pcos": {
        "title": "PCOS Management Diet",
        "icon": "🌸",
        "color": "#f472b6",
        "goal": "Reduce insulin resistance, balance androgens, restore cycle regularity",
        "daily_water": "3–3.5 litres",
        "foods_to_eat": [
            "Low-GI foods — oats, barley, legumes (reduce insulin resistance)",
            "Leafy greens — spinach, methi, kale (insulin sensitizing)",
            "Spearmint tea (clinically proven to reduce testosterone in PCOS)",
            "Fatty fish (omega-3 reduces androgens and inflammation)",
            "Berries (low sugar, high antioxidants)",
            "Cinnamon (reduces insulin resistance — proven in PCOS studies)",
            "Flaxseeds (phytoestrogens + lignans balance estrogen)",
            "Turmeric (reduces ovarian inflammation)",
            "Walnuts and almonds (SHBG-raising — reduces free testosterone)",
            "Apple cider vinegar before meals (improves insulin sensitivity)"
        ],
        "foods_to_avoid": [
            "Sugar and sweets (spikes insulin → increases androgen production)",
            "White rice, bread, refined flour (high GI → insulin resistance)",
            "Dairy (increases IGF-1 which worsens PCOS in some women)",
            "Processed foods and junk food",
            "Alcohol (stresses liver — liver detoxifies excess estrogen)",
            "Soy in large quantities (phytoestrogens may disrupt cycle)",
            "Trans fats — vanaspati, margarine, bakery items"
        ],
        "meals": {
            "breakfast": {
                "name": "Insulin-Balancing Breakfast",
                "foods": ["Oats with cinnamon + chia seeds + berries", "2 boiled eggs or paneer scramble", "Spearmint tea (2 cups daily)", "1 tbsp flaxseed ground"],
                "tip": "Add ¼ tsp cinnamon to every meal — it's clinically proven to improve insulin sensitivity in PCOS"
            },
            "mid_morning": {
                "name": "PCOS-Friendly Snack",
                "foods": ["10 almonds + 5 walnuts", "1 seasonal fruit (apple, pear — low GI)", "1 tsp apple cider vinegar in water"]
            },
            "lunch": {
                "name": "Androgen-Reducing Lunch",
                "foods": ["Bajra or jowar roti (2) — lower GI than wheat", "Methi or spinach dal", "Mixed vegetable sabzi", "Raita with flaxseed powder", "Salad with lemon"],
                "tip": "Eat protein + fibre first at each meal — delays glucose absorption and reduces insulin spike"
            },
            "evening_snack": {
                "name": "Hormone-Balancing Tea",
                "foods": ["Spearmint + cinnamon tea", "Roasted pumpkin seeds", "1 small fruit"]
            },
            "dinner": {
                "name": "Anti-Androgen Dinner",
                "foods": ["Grilled salmon or chicken or tofu", "Sauteed leafy greens with turmeric", "Small portion quinoa or brown rice", "Chamomile tea after dinner"],
                "tip": "Finish dinner by 7 PM — 12-hour overnight fast improves insulin sensitivity in PCOS"
            }
        },
        "lifestyle_tips": [
            "Inositol (myo-inositol 4g + d-chiro-inositol 400mg daily) — most evidence-backed PCOS supplement",
            "Spearmint tea 2 cups daily for 30 days measurably reduces testosterone",
            "30 minutes of moderate exercise daily — walking, yoga, cycling (not intense HIIT)",
            "Stress management is critical — cortisol directly worsens PCOS",
            "Sleep 7–9 hours — poor sleep worsens insulin resistance significantly",
            "Track your cycle with an app — identify patterns and progress",
            "Vitamin D deficiency is common in PCOS — get levels tested, supplement if needed"
        ]
    },
    "period_pain": {
        "title": "Period Pain Diet",
        "icon": "🌺",
        "color": "#f87171",
        "goal": "Reduce prostaglandins (pain chemicals) and ease cramping",
        "daily_water": "2.5–3 litres (warm water especially)",
        "foods_to_eat": [
            "Warm ginger tea (prostaglandin inhibitor — as effective as ibuprofen in studies)",
            "Omega-3 rich foods — flaxseeds, walnuts, salmon (reduce inflammatory prostaglandins)",
            "Dark leafy greens (magnesium relaxes uterine muscle)",
            "Dark chocolate 70%+ (magnesium + endorphin boost)",
            "Banana (potassium + B6 reduces bloating and mood swings)",
            "Chamomile tea (antispasmodic — relaxes uterine contractions)",
            "Turmeric milk (curcumin blocks prostaglandin synthesis)",
            "Pumpkin seeds (zinc reduces prostaglandin production)",
            "Warm soups and broths (hydrating, anti-inflammatory)",
            "Papaya (papain enzyme eases uterine contractions)"
        ],
        "foods_to_avoid": [
            "Salt and salty snacks (worsens bloating and water retention)",
            "Caffeine (constricts blood vessels → worsens cramps)",
            "Alcohol (worsens inflammation, dehydration, mood swings)",
            "Sugar (increases prostaglandin production → more pain)",
            "Red meat (arachidonic acid converts to inflammatory prostaglandins)",
            "Dairy (can increase prostaglandins in some women)",
            "Cold foods and ice water (causes uterine muscle spasm)"
        ],
        "meals": {
            "breakfast": {
                "name": "Cramp-Relief Breakfast",
                "foods": ["Warm oatmeal with banana and flaxseeds", "Ginger-turmeric tea", "2 squares dark chocolate"],
                "tip": "Ginger tea: boil 1-inch ginger + turmeric + black pepper for 10 minutes — drink 3x daily during period"
            },
            "mid_morning": {
                "name": "Pain-Reducing Snack",
                "foods": ["Chamomile tea (warm)", "Pumpkin seeds (2 tbsp)", "1 banana"]
            },
            "lunch": {
                "name": "Anti-Cramp Lunch",
                "foods": ["Light dal-rice with ghee", "Papaya chunks", "Warm vegetables — no raw salad during flow", "Jeera water to drink"],
                "tip": "Eat warm, cooked foods during your period — raw and cold foods increase cramping in Ayurveda and practice"
            },
            "evening_snack": {
                "name": "Soothing Evening Ritual",
                "foods": ["Warm turmeric golden milk", "Dates (2–3) for iron", "Handful of walnuts"]
            },
            "dinner": {
                "name": "Light Restorative Dinner",
                "foods": ["Khichdi with ghee (easy to digest)", "Warm sauteed vegetables", "Chamomile tea before bed", "Heating pad on belly after meal"],
                "tip": "Keep dinner light — heavy digestion diverts blood from uterus and worsens cramps"
            }
        },
        "lifestyle_tips": [
            "Apply castor oil pack on lower abdomen — reduces prostaglandins significantly",
            "Heating pad 15–20 minutes on lower belly — as effective as paracetamol in clinical trials",
            "Warm bath with 2 cups Epsom salt (magnesium absorbed through skin)",
            "Iron-rich foods in week 1 after period — replenish blood loss",
            "Vitamin D + omega-3 together reduce menstrual pain by 40% (study)",
            "Avoid cold baths, cold foods, strenuous exercise on day 1 and 2",
            "Track pain severity to spot patterns — worsening pain needs medical check"
        ]
    },
    "hormonal_balance": {
        "title": "Hormonal Balance Diet",
        "icon": "⚖️",
        "color": "#a78bfa",
        "goal": "Support liver detoxification of excess hormones and balance endocrine system",
        "daily_water": "3 litres",
        "foods_to_eat": [
            "Cruciferous vegetables — broccoli, cauliflower, cabbage (DIM compound detoxes estrogen)",
            "Flaxseeds (lignans regulate estrogen receptor activity)",
            "Fatty fish (omega-3 reduces hormonal inflammation)",
            "Eggs (cholesterol is precursor to all sex hormones — need healthy fats)",
            "Leafy greens (magnesium — cofactor for 300+ enzyme reactions including hormones)",
            "Avocado (monounsaturated fats support hormone production)",
            "Olive oil (polyphenols reduce hormonal inflammation)",
            "Fermented foods — curd, kimchi (gut microbiome regulates estrogen reabsorption)",
            "Pumpkin seeds (zinc — critical for progesterone production)",
            "Maca root powder (adaptogen — clinically shown to balance FSH, LH)"
        ],
        "foods_to_avoid": [
            "Plastic-bottled water (BPA is a xenoestrogen — disrupts hormones)",
            "Non-organic produce with pesticides (endocrine disruptors)",
            "Refined sugar (disrupts insulin which disrupts all other hormones)",
            "Alcohol (impairs liver — liver detoxes excess estrogen)",
            "Excess soy (phytoestrogens may mimic estrogen in excess)",
            "Processed foods with artificial additives",
            "Non-stick cookware (PFOA is an endocrine disruptor — use cast iron or steel)"
        ],
        "meals": {
            "breakfast": {
                "name": "Hormone-Building Breakfast",
                "foods": ["2 eggs scrambled in ghee or coconut oil", "Whole grain toast with avocado", "Flaxseed-berry smoothie", "Maca latte (maca + warm milk + cinnamon)"],
                "tip": "Fat is essential for hormone production — never eat low-fat during hormonal recovery"
            },
            "mid_morning": {
                "name": "Estrogen-Balance Snack",
                "foods": ["Broccoli florets with hummus", "Pumpkin seeds", "Green tea"]
            },
            "lunch": {
                "name": "Liver-Support Lunch",
                "foods": ["Brown rice + lentils (complete protein for hormone enzyme production)", "Broccoli + cauliflower sabzi with turmeric", "Fermented pickle or curd", "Salad with olive oil + lemon"],
                "tip": "Cruciferous vegetables 1 cup daily is the most evidence-backed dietary strategy for estrogen balance"
            },
            "evening_snack": {
                "name": "Adaptogen Ritual",
                "foods": ["Ashwagandha + warm milk (adaptogen for cortisol + sex hormone balance)", "Walnuts (10)", "1 small fruit"]
            },
            "dinner": {
                "name": "Hormone-Repair Dinner",
                "foods": ["Salmon or eggs or tofu", "Roasted cruciferous vegetables", "Quinoa or small portion rice", "Warm chamomile + maca tea"],
                "tip": "Support liver nightly — it detoxes excess hormones while you sleep"
            }
        },
        "lifestyle_tips": [
            "Switch to glass or stainless steel water bottles — BPA disrupts every hormone",
            "Wash produce thoroughly or buy organic — pesticides are estrogen mimics",
            "DIM supplement 100–200mg daily: most studied supplement for estrogen dominance",
            "Seed cycling: pumpkin+flax seeds day 1–14, sesame+sunflower seeds day 15–28",
            "Liver support: milk thistle supplement protects liver that detoxes hormones",
            "Reduce body fat if overweight — fat tissue produces excess estrogen",
            "Check for thyroid issues — hypothyroidism disrupts all other hormones"
        ]
    },
    "thyroid": {
        "title": "Thyroid Support Diet",
        "icon": "🦋",
        "color": "#34d399",
        "goal": "Nourish thyroid gland and support T3/T4 hormone production",
        "daily_water": "2.5–3 litres",
        "foods_to_eat": [
            "Iodine-rich foods — seaweed, iodized salt, fish (for T4 production)",
            "Selenium foods — Brazil nuts (2 per day), eggs, tuna (converts T4→T3)",
            "Zinc foods — pumpkin seeds, legumes, beef (cofactor for thyroid hormones)",
            "Vitamin D foods — fatty fish, eggs, fortified milk (immune regulation of thyroid)",
            "Tyrosine foods — eggs, chicken, dairy (amino acid in thyroid hormones)",
            "Coconut oil (MCTs support thyroid function)",
            "Bone broth (glycine supports thyroid conversion)",
            "Blueberries (antioxidants protect thyroid from autoimmune damage)",
            "Beans and legumes (zinc + iron for thyroid enzyme function)",
            "Apple cider vinegar (improves thyroid hormone uptake)"
        ],
        "foods_to_avoid": [
            "Raw cruciferous vegetables in large amounts (goitrogens block iodine — cook them)",
            "Soy in excess (blocks thyroid hormone absorption — space from medication)",
            "Gluten (Hashimoto's is linked to gluten sensitivity — consider testing)",
            "Fluoridated water in excess (competes with iodine — filter water)",
            "Processed foods (contain bromine which competes with iodine)",
            "Excess calcium supplements near medication (blocks T4 absorption)",
            "Coffee within 1 hour of thyroid medication (reduces absorption by 25%)"
        ],
        "meals": {
            "breakfast": {
                "name": "Thyroid-Activating Breakfast",
                "foods": ["2 eggs scrambled (selenium + iodine + tyrosine)", "Whole grain toast", "1 Brazil nut (daily selenium dose)", "Warm water with apple cider vinegar"],
                "tip": "Take thyroid medication 30–60 minutes BEFORE breakfast — then eat. Never skip this timing."
            },
            "mid_morning": {
                "name": "Metabolism Booster Snack",
                "foods": ["Iodine-fortified yogurt", "Pumpkin seeds", "Green tea"]
            },
            "lunch": {
                "name": "T4-to-T3 Converting Lunch",
                "foods": ["Grilled or steamed fish + lemon", "Cooked (not raw) broccoli or spinach", "Brown rice", "Lentil soup", "Salad"],
                "tip": "Cook cruciferous vegetables to reduce goitrogens — steaming reduces 30% of goitrogenic activity"
            },
            "evening_snack": {
                "name": "Thyroid-Nourishing Snack",
                "foods": ["Coconut water (iodine + electrolytes)", "Handful of pumpkin seeds + almonds", "1 fruit"]
            },
            "dinner": {
                "name": "Selenium & Zinc Repair Dinner",
                "foods": ["Salmon or eggs or legumes", "Cooked leafy greens with coconut oil", "Quinoa", "Warm turmeric + ginger tea"],
                "tip": "Selenium is the most critical mineral for thyroid — 2 Brazil nuts daily meets your entire requirement"
            }
        },
        "lifestyle_tips": [
            "Test TSH, Free T3, Free T4, and thyroid antibodies — not just TSH alone",
            "Take thyroid medication consistently — same time, same conditions every day",
            "Avoid iodine excess — too much is as harmful as too little for thyroid",
            "Selenium supplement 200mcg daily if dietary intake is low",
            "Reduce stress — cortisol directly suppresses thyroid function",
            "Get 7–9 hours sleep — thyroid hormone production peaks during deep sleep",
            "Regular thyroid ultrasound if you have nodules — monitor closely"
        ]
    },
    "menopause": {
        "title": "Menopause Support Diet",
        "icon": "🌙",
        "color": "#fb923c",
        "goal": "Reduce hot flashes, support bone density, and ease the transition",
        "daily_water": "3 litres",
        "foods_to_eat": [
            "Phytoestrogen foods — soy, flaxseeds, sesame (gentle estrogen-like effect)",
            "Calcium-rich foods — dairy, fortified plant milks, sesame, ragi (bone density)",
            "Vitamin K2 foods — fermented foods, natto, egg yolk (directs calcium to bones)",
            "Fatty fish (omega-3 reduces hot flash frequency and severity)",
            "Flaxseeds (lignans reduce hot flashes by 57% in studies)",
            "Leafy greens (magnesium + calcium for bone and sleep)",
            "Berries (antioxidants slow cellular aging)",
            "Collagen-building foods — bone broth, eggs, vitamin C rich foods",
            "Pumpkin seeds (magnesium + zinc for sleep and mood)",
            "Turmeric (reduces inflammatory hot flash triggers)"
        ],
        "foods_to_avoid": [
            "Caffeine and alcohol (hot flash triggers — eliminate or drastically reduce)",
            "Spicy food (triggers hot flashes immediately in most women)",
            "Sugar and refined carbs (accelerate bone loss and weight gain)",
            "Hot beverages during a flash (obvious trigger — wait until it passes)",
            "Processed foods (high sodium worsens bone loss)",
            "Low-fat diet (estrogen requires fat for synthesis)",
            "Smoking/tobacco (worsens every menopause symptom)"
        ],
        "meals": {
            "breakfast": {
                "name": "Bone-Building Breakfast",
                "foods": ["Ragi porridge or oatmeal with flaxseeds (phytoestrogens)", "Fortified milk or soy milk (calcium)", "Sesame seeds sprinkled on top", "Warm ginger tea — no coffee"],
                "tip": "2 tablespoons of ground flaxseeds daily reduces hot flash frequency by over 50% in clinical studies"
            },
            "mid_morning": {
                "name": "Hot-Flash Cooling Snack",
                "foods": ["Cool (not iced) fennel seed water", "A few almonds and dates", "1 seasonal fruit"]
            },
            "lunch": {
                "name": "Estrogen-Support Lunch",
                "foods": ["Ragi roti or whole grain roti", "Soy or rajma curry", "Sesame-sprinkled salad", "Curd (probiotics + calcium)", "Vegetable sabzi with turmeric"],
                "tip": "Eat slowly and in a cool environment — fast eating and heat trigger hot flashes"
            },
            "evening_snack": {
                "name": "Bone & Mood Ritual",
                "foods": ["Warm golden milk (turmeric + milk + black pepper)", "Pumpkin seeds", "Dates (2)"]
            },
            "dinner": {
                "name": "Sleep & Recovery Dinner",
                "foods": ["Salmon or tofu (omega-3 + phytoestrogens)", "Leafy greens sauteed in olive oil", "Small carb portion — roti or rice", "Chamomile + ashwagandha tea 30 min before bed"],
                "tip": "Maintain a cool bedroom 18–20°C and use cotton sheets — environment is as important as diet for hot flashes"
            }
        },
        "lifestyle_tips": [
            "Weight-bearing exercise daily — walking, yoga, resistance training builds bone density",
            "Calcium 1200mg + Vitamin D 2000IU + K2 100mcg daily — the bone protection trio",
            "Black cohosh supplement: most studied herb for hot flash reduction (consult doctor)",
            "Keep a symptom journal — identify your personal hot flash food triggers",
            "Cool packs in freezer — apply to neck and wrists at start of hot flash",
            "Pelvic floor exercises (Kegels) daily — reduces urinary symptoms of menopause",
            "HRT discussion with doctor — modern HRT has an excellent safety profile for most women"
        ]
    },
    "weight_loss": {
        "title": "Weight Loss Diet Plan",
        "icon": "⚖️",
        "color": "#f97316",
        "goal": "Boost metabolism, reduce fat, and maintain lean muscle",
        "daily_water": "3.5–4 litres",
        "foods_to_eat": [
            "Moong dal and lentils (high protein, low calorie)",
            "Oats and whole grains (slow-release energy)",
            "Green vegetables (broccoli, cucumber, spinach)",
            "Chicken breast, fish, eggs (lean protein)",
            "Greek yogurt (protein + probiotics)",
            "Apple cider vinegar (appetite control)",
            "Chia seeds and flaxseeds (omega-3 + fibre)",
            "Green tea (boosts metabolism by 4–5%)",
            "Amla and lemon (vitamin C for fat oxidation)",
            "Almonds (healthy fats, reduces hunger)"
        ],
        "foods_to_avoid": [
            "Sugar, sweets, chocolates, cold drinks",
            "Fried foods (samosa, chips, pakoda)",
            "White rice, maida (refined carbs)",
            "Alcohol and packaged juices",
            "Processed meats and fast food",
            "High-fat dairy (full-fat cheese, cream)",
            "Late-night heavy meals",
            "Skipping meals (slows metabolism)"
        ],
        "meals": {
            "breakfast": {
                "name": "Metabolism Kickstart Breakfast",
                "foods": ["Oats with chia seeds and berries", "2 boiled eggs or 1 cup Greek yogurt", "1 glass warm lemon water", "Green tea"],
                "tip": "Eat within 1 hour of waking — delays spike metabolism. Add cinnamon to oats to regulate blood sugar."
            },
            "mid_morning": {
                "name": "Mid-Morning Snack",
                "foods": ["10–12 almonds", "1 seasonal fruit (apple or guava)", "Herbal tea"],
                "tip": "Almonds keep you full for 2–3 hours and reduce overall calorie intake."
            },
            "lunch": {
                "name": "Balanced Protein Lunch",
                "foods": ["1 cup brown rice or 2 rotis", "Dal or grilled chicken/fish", "Large salad with lemon dressing", "Curd (small bowl)", "1 cup sabzi (no oil or minimal oil)"],
                "tip": "Eat your largest meal at lunch — your digestive fire is strongest between 12–2 PM."
            },
            "evening_snack": {
                "name": "Pre-Workout Snack",
                "foods": ["1 banana or dates (2–3)", "Peanut butter (1 tbsp) on rye cracker", "Green tea or black coffee"],
                "tip": "If exercising in the evening, eat this 30 minutes before your workout."
            },
            "dinner": {
                "name": "Light Protein Dinner",
                "foods": ["Moong dal or soup", "2 rotis or 1 cup brown rice (small portion)", "Steamed vegetables", "Salad", "Warm turmeric milk before bed"],
                "tip": "Finish dinner by 8 PM. No eating after 9 PM."
            }
        },
        "lifestyle_tips": [
            "Walk 10,000 steps per day — even split into 3 walks of 20 minutes",
            "Sleep 7–8 hours — poor sleep increases ghrelin (hunger hormone) by 28%",
            "Practice yoga for 30 minutes daily — especially Surya Namaskar (burns 300 cal/hour)",
            "Eat slowly and chew 20–30 times per bite — reduces intake by 20%",
            "Never skip breakfast — it sets your metabolism for the whole day",
            "Drink 1 glass of water before every meal — reduces calorie intake",
            "Weigh yourself weekly (not daily) to track real progress"
        ]
    },
}

def get_diet_plan(issue_id):
    """Return diet plan for given issue, or None if not found."""
    return DIET_DATA.get(issue_id)


# ── Women Special Routes ─────────────────────────────────
@app.route('/women')
def women_home():
    return render_template('women_home.html', issues=WOMEN_DATA)

@app.route('/women/<issue_id>')
def women_detail(issue_id):
    # Support both hormonal_balance and hormonal_imbalance
    if issue_id == 'hormonal_imbalance':
        issue_id = 'hormonal_balance'
    issue = WOMEN_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    return render_template('women_detail.html', issue=issue, issue_id=issue_id)

# ── Diet Plan Routes ─────────────────────────────────────
@app.route('/diet')
def diet_home():
    # Combine all issues (yoga + women) for selection
    all_issues = {}
    for k, v in YOGA_DATA.items():
        all_issues[k] = {"title": v["title"], "icon": v["icon"], "color": v["color"], "source": "yoga"}
    for k, v in WOMEN_DATA.items():
        all_issues[k] = {"title": v["title"], "icon": v["icon"], "color": v["color"], "source": "women"}
    return render_template('diet_home.html', issues=all_issues)

@app.route('/diet/<issue_id>')
def diet_plan(issue_id):
    plan = get_diet_plan(issue_id)
    if not plan:
        return "Diet plan not found", 404
    return render_template('diet_plan.html', plan=plan, issue_id=issue_id)

@app.route('/api/diet/<issue_id>')
def api_diet(issue_id):
    plan = get_diet_plan(issue_id)
    if not plan:
        return jsonify({"error": "Not found"}), 404
    return jsonify(plan)



# ── Women Module — Full Session Routes ──────────────────
@app.route('/women/<issue_id>/poses')
def women_poses(issue_id):
    issue = WOMEN_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    return render_template('women_poses.html', issue=issue, issue_id=issue_id)


@app.route('/women/<issue_id>/instruction/<pose_id>')
def women_instruction(issue_id, pose_id):
    issue = WOMEN_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    pose = next((p for p in issue['poses'] if p['id'] == pose_id), None)
    if not pose:
        return "Pose not found", 404
    pose_index  = next(i for i, p in enumerate(issue['poses']) if p['id'] == pose_id)
    total_poses = len(issue['poses'])
    image_file  = f"women/{pose_id}.jpg"
    return render_template('women_instruction.html',
                           pose=pose, issue=issue, issue_id=issue_id,
                           pose_index=pose_index, total_poses=total_poses,
                           image_file=image_file)


@app.route('/women/<issue_id>/detect/<pose_id>')
def women_detect(issue_id, pose_id):
    issue = WOMEN_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    pose = next((p for p in issue['poses'] if p['id'] == pose_id), None)
    if not pose:
        return "Pose not found", 404
    pose_index  = next(i for i, p in enumerate(issue['poses']) if p['id'] == pose_id)
    total_poses = len(issue['poses'])
    next_pose   = issue['poses'][pose_index + 1] if pose_index + 1 < total_poses else None
    return render_template('women_detect.html',
                           pose=pose, issue=issue, issue_id=issue_id,
                           pose_index=pose_index, total_poses=total_poses,
                           next_pose=next_pose)


@app.route('/women/<issue_id>/summary')
def women_summary(issue_id):
    issue = WOMEN_DATA.get(issue_id)
    if not issue:
        return "Not found", 404
    return render_template('women_summary.html', issue=issue, issue_id=issue_id)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
