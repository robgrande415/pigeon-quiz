import random
from datetime import date

from flask import Flask, render_template


app = Flask(__name__)


FACTS = [
    "Pigeons can recognize themselves in mirrors, a rare ability among non-human animals.",
    "Rock pigeons were domesticated thousands of years ago and are the ancestors of city pigeons.",
    "A pigeon can find its way home from hundreds of miles away using a mix of visual landmarks, smell, the sun, and Earth's magnetic field.",
    "Pigeons produce a nutrient-rich \"crop milk\" that both parents feed to their chicks.",
    "Pigeons can distinguish between different human faces and remember people who treat them well or badly.",
    "A pigeon bobs its head while walking to stabilize its view of the world between steps.",
    "Pigeons have been trained to tell the difference between paintings by artists such as Monet and Picasso.",
    "During both World Wars, messenger pigeons carried important notes across dangerous areas when radio was unreliable.",
    "Pigeon flocks often synchronize their turns because each bird reacts quickly to the movement of nearby birds.",
    "A pigeon has excellent color vision and can see ultraviolet light that humans cannot see.",
    "The iridescent green and purple feathers on many pigeons come from microscopic feather structures, not pigment alone.",
    "Pigeons usually mate for life, and both parents take turns incubating eggs.",
    "Pigeon chicks are called squabs, and they stay hidden in nests until they are already fairly large.",
    "City pigeons are descendants of cliff-dwelling rock doves, which is why ledges and buildings suit them so well.",
]


FACT_DETAILS = {
    "Pigeons can recognize themselves in mirrors, a rare ability among non-human animals.": "In mirror-recognition tests, researchers look for whether an animal uses the reflection to inspect its own body instead of treating the reflection like another animal. Pigeons can learn to use mirror information this way, which points to unusually flexible visual cognition.",
    "Rock pigeons were domesticated thousands of years ago and are the ancestors of city pigeons.": "Rock pigeons naturally nest on cliffs, then humans bred them for food, messaging, racing, and appearance. Birds that escaped or were released adapted easily to buildings because ledges and rooftops resemble cliff faces.",
    "A pigeon can find its way home from hundreds of miles away using a mix of visual landmarks, smell, the sun, and Earth's magnetic field.": "Homing is not one sense doing all the work. Pigeons appear to combine a sun compass, familiar landmarks, odor maps, and magnetic cues, then weight those signals differently depending on the route and weather.",
    "Pigeons produce a nutrient-rich \"crop milk\" that both parents feed to their chicks.": "Crop milk forms when cells in the crop lining grow, fill with fat and protein, and slough off into a soft food. Because both parents can produce it, newly hatched squabs get dense nutrition before they can handle seeds.",
    "Pigeons can distinguish between different human faces and remember people who treat them well or badly.": "Pigeons are strong visual learners. In experiments, they can associate a particular face with a past outcome and keep recognizing that person even when clothing changes, so the face itself carries the memory.",
    "A pigeon bobs its head while walking to stabilize its view of the world between steps.": "The motion is really a hold-and-thrust pattern. The head stays briefly fixed while the body moves forward, giving the eyes a stable image, then the head quickly catches up for the next step.",
    "Pigeons have been trained to tell the difference between paintings by artists such as Monet and Picasso.": "Researchers trained pigeons with food rewards, not Monet or Picasso. A pigeon pecking the correct artist category was rewarded, and over many trials the birds learned visual patterns such as color, texture, edges, and composition well enough to classify paintings they had not seen before.",
    "During both World Wars, messenger pigeons carried important notes across dangerous areas when radio was unreliable.": "A homing pigeon wants to return to its loft, so handlers transported birds away from home and released them with tiny message capsules. Their speed, small size, and homing drive made them useful when wires, runners, or radio links failed.",
    "Pigeon flocks often synchronize their turns because each bird reacts quickly to the movement of nearby birds.": "Flock turns emerge from local coordination. Each bird tracks nearby neighbors and adjusts its own direction within fractions of a second, so a change can ripple through the flock without a single permanent leader.",
    "A pigeon has excellent color vision and can see ultraviolet light that humans cannot see.": "Pigeons have more color-sensitive cone types than humans, including cones tuned to ultraviolet wavelengths. That expands the visual information available in feathers, food, and sky conditions beyond what our eyes can detect.",
    "The iridescent green and purple feathers on many pigeons come from microscopic feather structures, not pigment alone.": "Iridescence is structural color. Tiny feather structures reflect and interfere with light waves, so different wavelengths dominate from different angles and the neck shifts between green, purple, and bronze tones.",
    "Pigeons usually mate for life, and both parents take turns incubating eggs.": "Pair bonding supports shared parental work. The female and male trade incubation shifts and both later produce crop milk, which helps keep eggs warm and chicks fed without one parent doing everything.",
    "Pigeon chicks are called squabs, and they stay hidden in nests until they are already fairly large.": "Squabs hatch helpless and grow inside tucked-away nest sites while their parents feed them crop milk. By the time they leave the nest, they are feathered and close to adult size, so people rarely notice the baby stage.",
    "City pigeons are descendants of cliff-dwelling rock doves, which is why ledges and buildings suit them so well.": "Urban architecture recreates the vertical surfaces and sheltered ledges of rocky cliffs. That inherited nesting preference makes window ledges, bridges, and rooftops feel like usable habitat.",
}


FALSE_CHOICES = [
    {
        "text": "Pigeons cannot see color and rely only on scent to find food.",
        "correction": "Pigeons have strong color vision and can see ultraviolet light, so they are not limited to scent.",
    },
    {
        "text": "Pigeon parents abandon their chicks as soon as the eggs hatch.",
        "correction": "Both pigeon parents care for their chicks and feed them nutrient-rich crop milk after hatching.",
    },
    {
        "text": "City pigeons are a separate species from rock doves and are not related to them.",
        "correction": "City pigeons are descended from rock doves, which is why buildings and ledges suit them so well.",
    },
    {
        "text": "Pigeons are unable to remember human faces for more than a few minutes.",
        "correction": "Pigeons can distinguish between human faces and remember people who treated them well or badly.",
    },
    {
        "text": "Pigeons have no role in human history because they cannot carry messages.",
        "correction": "Messenger pigeons carried important notes during both World Wars when radio was unreliable.",
    },
    {
        "text": "A pigeon's neck feathers are shiny because they are coated in oil from city streets.",
        "correction": "The shine comes from microscopic feather structures that scatter light, creating iridescent green and purple colors.",
    },
    {
        "text": "Pigeons always migrate thousands of miles every winter like arctic seabirds.",
        "correction": "Pigeons are not known for long seasonal migrations; many city pigeons stay close to reliable food and nesting sites.",
    },
    {
        "text": "Pigeon chicks leave the nest within a few hours of hatching.",
        "correction": "Pigeon chicks, called squabs, stay in the nest until they are already fairly large.",
    },
    {
        "text": "Only female pigeons incubate eggs while males leave the nest permanently.",
        "correction": "Pigeons usually mate for life, and both parents take turns incubating their eggs.",
    },
    {
        "text": "Pigeons navigate only by following roads and train tracks from above.",
        "correction": "Homing pigeons use several cues, including landmarks, smell, the sun, and Earth's magnetic field.",
    },
    {
        "text": "Pigeons cannot fly in coordinated flocks because each bird turns randomly.",
        "correction": "Pigeon flocks can turn in sync because each bird reacts quickly to nearby birds.",
    },
    {
        "text": "Domestic pigeons were first bred from penguins because both birds have short legs.",
        "correction": "Domestic pigeons were bred from rock pigeons, not penguins.",
    },
]


PHOTOS = [
    {
        "title": "Rock pigeon close-up",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Rock%20Pigeon%20Columba%20livia%203264px.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Rock_Pigeon_Columba_livia_3264px.jpg",
    },
    {
        "title": "Feral pigeon in Bangalore",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Rock%20Pigeon%20Columba%20livia.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Rock_Pigeon_Columba_livia.jpg",
    },
    {
        "title": "Common pigeon",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Commonpigeon.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Commonpigeon.jpg",
    },
    {
        "title": "Red rock pigeon",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Red%20columba%20livia.JPG?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Red_columba_livia.JPG",
    },
    {
        "title": "Pigeon on a perch",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Columba%20livia.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Columba_livia.jpg",
    },
    {
        "title": "Rock pigeon profile",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Rock%20pigeon%20or%20common%20pigeon%20%28Columba%20livia%29.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Rock_pigeon_or_common_pigeon_(Columba_livia).jpg",
    },
    {
        "title": "Pigeon at Fröttmaning station",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/20220926%20Columba%20livia.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:20220926_Columba_livia.jpg",
    },
    {
        "title": "Feral pigeon in Germany",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Columba%20livia%20LC0199.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Columba_livia_LC0199.jpg",
    },
]


def get_daily_choices(current_date, correct_fact):
    rng = random.Random(current_date.toordinal())
    selected_decoys = rng.sample(FALSE_CHOICES, k=3)
    choices = [
        {"text": correct_fact, "is_correct": True, "correction": FACT_DETAILS[correct_fact]},
        *[
            {
                "text": decoy["text"],
                "is_correct": False,
                "correction": decoy["correction"],
            }
            for decoy in selected_decoys
        ],
    ]
    rng.shuffle(choices)
    return choices


def get_daily_entry(for_date=None):
    current_date = for_date or date.today()
    fact_index = current_date.toordinal() % len(FACTS)
    photo_index = current_date.toordinal() % len(PHOTOS)
    fact = FACTS[fact_index]

    return {
        "date": current_date,
        "fact": fact,
        "photo": PHOTOS[photo_index],
        "choices": get_daily_choices(current_date, fact),
    }


@app.get("/")
def index():
    return render_template("index.html", entry=get_daily_entry())
