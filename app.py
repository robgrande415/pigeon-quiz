import random
from datetime import date, timedelta

from flask import Flask, render_template, request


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


ADDITIONAL_FACT_DETAILS = {
    "The scientific name of the rock pigeon is Columba livia.": "Columba is the genus that includes several medium-to-large pigeons, while livia identifies the rock pigeon species from which domestic and feral pigeons descend.",
    "Pigeons and doves belong to the bird family Columbidae.": "The family Columbidae contains hundreds of species found on every continent except Antarctica. The everyday labels \"pigeon\" and \"dove\" do not mark a strict scientific division.",
    "There is no formal biological boundary separating animals called pigeons from animals called doves.": "Common names often call smaller, more delicate-looking columbids doves and larger ones pigeons, but taxonomy places them together in Columbidae.",
    "A typical pigeon has 10 primary flight feathers on each wing.": "Primary feathers attach to the outer wing and provide much of the thrust used in flight. Pigeons replace worn flight feathers gradually during molt.",
    "Pigeons have powerful breast muscles that drive the downstroke of their wings.": "The large pectoralis muscles pull the wings downward, while smaller supracoracoideus muscles raise them through a tendon-and-pulley arrangement at the shoulder.",
    "A pigeon's lightweight skeleton is reinforced in places to withstand the forces of flight.": "Bird bones balance low mass with strength through hollow spaces, internal struts, and fused sections. The rigid torso gives flight muscles a stable platform.",
    "Pigeons breathe with the help of air sacs as well as lungs.": "Air sacs move air through a bird's relatively rigid lungs in a highly efficient flow-through system, helping supply oxygen during demanding flight.",
    "Fresh air passes through a pigeon's lungs during both inhalation and exhalation.": "A bird's air sacs act like bellows, routing air so gas-exchange surfaces receive oxygen-rich airflow across more of the breathing cycle than mammalian lungs do.",
    "Pigeons do not have teeth.": "They pick up food with the bill, soften or store it in the crop, and use the muscular gizzard to grind it, often with help from swallowed grit.",
    "The crop is an expandable pouch in a pigeon's esophagus.": "It lets a pigeon collect food quickly and digest it later in greater safety. During breeding, its lining also produces crop milk.",
    "A pigeon's gizzard mechanically crushes hard food.": "Strong muscular walls contract around seeds and grit, replacing much of the grinding work that teeth perform in mammals.",
    "Pigeons can drink by placing their bill in water and swallowing continuously.": "Unlike many birds that scoop water and tip the head back, pigeons can use the tongue and throat to draw up water while the bill remains submerged.",
    "A pigeon's nostrils are located near the base of its bill.": "The nostrils open beside a pale, fleshy structure called the cere, which is especially conspicuous in many domestic and feral pigeons.",
    "The fleshy area above a pigeon's bill is called the cere.": "The cere surrounds the nostrils and varies in size and texture with age, breed, and health. It is not the pigeon's brain or an extra beak.",
    "Pigeons protect their eyes with a translucent third eyelid.": "The nictitating membrane sweeps across the eye to moisten and shield it while allowing some vision, which is useful during flight and dusty conditions.",
    "A pigeon can move each eye's field of view largely independently.": "Eyes mounted on the sides of the head create a broad visual field. Pigeons combine monocular views with a narrower region of binocular overlap.",
    "Pigeons have a small region of binocular vision in front of the bill.": "The overlap between the two eyes helps with close-range tasks such as judging the position of a seed before pecking.",
    "Pigeons can detect rapid flicker that may look continuous to humans.": "Their visual systems resolve fast changes in light, an advantage for controlling movement during flight. A slowly refreshing display can therefore appear more flickery to them.",
    "Pigeon hearing includes frequencies lower than the deepest sounds humans normally hear.": "Experiments show that pigeons can detect infrasound. Researchers have investigated whether distant low-frequency sounds also contribute to navigation.",
    "The feathers covering a pigeon's ear opening help streamline and protect it.": "Birds have ear openings rather than external ear flaps. Specialized feathers let sound pass while reducing debris and turbulence.",
    "Pigeons preen to clean and realign their feathers.": "Using the bill, a pigeon removes dirt and parasites and reconnects tiny feather structures so the vane remains smooth and effective for insulation and flight.",
    "A gland near the base of a pigeon's tail supplies oil used during preening.": "The uropygial gland produces an oily secretion that birds spread over their plumage. It helps condition feathers but is not the source of neck iridescence.",
    "Pigeons bathe in both water and dust.": "Water bathing cleans and rearranges plumage, while dust can absorb excess oil and help dislodge debris or external parasites.",
    "Pigeons fluff their feathers to trap insulating air in cold weather.": "Raising the feathers creates a thicker layer of still air near the skin, reducing heat loss and making the bird look rounder.",
    "Pigeons cool themselves partly by panting.": "Because birds do not sweat like humans, rapid breathing increases evaporation from moist respiratory surfaces when temperatures rise.",
    "Pigeons may hold a wing away from the body when they are hot.": "Exposing less-feathered areas beneath the wing increases heat loss. Shade, bathing, panting, and reduced activity also help regulate body temperature.",
    "A pigeon's normal body temperature is higher than a human's.": "Like many active birds, pigeons maintain a temperature around 40 to 42 degrees Celsius, or roughly 104 to 108 degrees Fahrenheit.",
    "A resting pigeon's heart beats hundreds of times per minute.": "Its cardiovascular system must deliver oxygen rapidly to flight muscles. Heart rate climbs still higher during vigorous flight.",
    "Pigeons sleep with the head tucked into their feathers.": "Tucking reduces exposed surface area and heat loss. Birds also choose sheltered roosts that offer protection from weather and predators.",
    "Pigeons can take brief naps during the day.": "Their sleep is divided into bouts rather than one human-like nighttime block, especially where disturbance or feeding opportunities interrupt rest.",
    "A pigeon has 12 tail feathers in the usual arrangement.": "The tail feathers, called rectrices, spread and tilt to help brake, steer, and maintain stability during flight and landing.",
    "A pigeon's tail acts as both a rudder and an air brake.": "Fanning the tail increases drag for landing, while asymmetrical adjustments help the bird turn and correct its balance.",
    "Pigeons can launch into flight without a running start.": "A forceful jump and rapid first wingbeats generate lift from a standstill, letting a pigeon escape quickly from a ledge or street.",
    "Pigeons clap their wings during some display flights.": "A displaying bird can strike its wings together above or below the body, producing audible claps that advertise vigor and attract attention.",
    "Male pigeons often court by bowing, cooing, and turning in circles.": "The display commonly includes an inflated crop, lowered head, spread tail, and repeated pursuit of the prospective mate.",
    "Courtship feeding is part of pigeon pair formation.": "A male may place his bill inside the female's and regurgitate food. This resembles later chick feeding and helps reinforce the pair bond.",
    "Pigeon pairs often share nest-building duties.": "The male commonly brings twigs and other material while the female arranges them, gradually producing a simple platform nest.",
    "Pigeon nests are usually simple platforms rather than woven cups.": "Rock pigeons evolved to nest on sheltered ledges, where a loose arrangement of sticks is often enough to keep eggs from rolling.",
    "A pigeon commonly lays two eggs in a clutch.": "One or two white eggs are typical, with two especially common. Both parents incubate them for a little over two weeks.",
    "Rock pigeon eggs are usually plain white.": "Because the ancestral birds nest in sheltered crevices rather than exposed ground sites, their eggs have little need for camouflage.",
    "Pigeon eggs generally hatch after about 17 to 19 days of incubation.": "Timing varies with conditions and when steady incubation begins. The parents alternate shifts to maintain suitable warmth.",
    "Newly hatched squabs are nearly helpless.": "They hatch with sparse down, closed or partly closed eyes, and limited ability to regulate temperature, so they depend completely on their parents.",
    "Both male and female pigeons can produce crop milk.": "Hormonal changes stimulate the crop lining in each parent. This shared ability is unusual among birds and supports continuous feeding of young squabs.",
    "Pigeon crop milk contains living cells as well as fat and protein.": "It consists largely of nutrient-filled cells shed from the crop lining, unlike mammalian milk, which is secreted by mammary glands.",
    "A squab's first food is almost entirely crop milk.": "The parents initially feed the soft material without hard seeds. They gradually mix in more partly digested adult food as the chick grows.",
    "Young pigeons insert their bills into a parent's mouth to feed.": "The parent regurgitates crop contents while the chick reaches into the open bill, the reverse of the feeding posture seen in many songbirds.",
    "Pigeon parents can recognize when their chicks are begging for food.": "Movements and calls around the bill stimulate feeding. As squabs mature, their stronger begging helps regulate how often parents deliver food.",
    "Squabs grow remarkably quickly on crop milk and regurgitated food.": "Their nutrient-dense diet supports rapid development, allowing them to approach adult size before leaving the nest at roughly four to six weeks.",
    "Juvenile pigeons often have duller eyes and a less prominent cere than adults.": "Young feral pigeons can also lack the bright neck sheen and clean white cere of mature birds, though appearance varies widely.",
    "Pigeons can breed during much of the year when food and shelter are reliable.": "Urban heat, protected ledges, and steady food supplies can extend the breeding season beyond the spring peak seen in harsher environments.",
    "Pigeons reuse successful nest sites.": "A bonded pair may add new material for later clutches, and accumulated droppings can cement the simple nest into a more substantial platform.",
    "Rock pigeons naturally prefer cavities, caves, and cliff ledges for nesting.": "These locations shelter eggs from rain and reduce access for some predators. Buildings provide many close architectural substitutes.",
    "Pigeons defend a small nesting territory rather than a large feeding territory.": "A pair may guard the immediate ledge or nest while tolerating many other pigeons at shared feeding grounds.",
    "A pigeon's coo is produced in the syrinx.": "The syrinx is the bird vocal organ located near the junction of the windpipe and bronchi, rather than in a mammalian-style larynx.",
    "Pigeons use different coos for courtship, alarm, and nest communication.": "Their calls may sound similar to people, but rhythm, posture, and context convey different messages to mates, rivals, and chicks.",
    "Pigeon chicks can make soft squeaking calls long before they look like adults.": "These nest calls help solicit food and maintain contact with parents in the dim, sheltered places where squabs develop.",
    "Pigeons use posture as well as sound to communicate.": "An inflated crop, bowed head, wing twitch, tail spread, or upright stance can signal courtship, begging, submission, or aggression.",
    "Pigeons establish social hierarchies in flocks.": "Repeated interactions create rank relationships that influence access to food and favored perches, although positions can change with context.",
    "Individual pigeons in a flock do not all contribute equally to navigation.": "Tracking studies have found flexible leadership hierarchies: some birds more often influence direction, while others tend to follow.",
    "Experienced pigeons can improve a flock's route over repeated journeys.": "Pairs and groups may combine individual knowledge and gradually refine their path, showing a form of cumulative route improvement.",
    "Homing pigeons learn prominent landmarks near their loft.": "On familiar journeys they may follow roads, coastlines, rivers, and other visual features, especially during the final approach home.",
    "Pigeons compensate for the sun's movement when using it as a compass.": "Their internal biological clock helps them interpret the sun's changing position, so clock-shifting experiments can predictably alter initial headings.",
    "Odors carried on regional winds can help pigeons build a map of unfamiliar areas.": "The olfactory-map hypothesis proposes that young birds learn which airborne odor mixtures arrive from different directions around home.",
    "Magnetic information appears to be one of several cues available to homing pigeons.": "Experiments indicate sensitivity to Earth's magnetic field, but pigeons do not rely on a magnetic compass alone; weather, smell, sun, and landmarks also matter.",
    "Homing ability combines locating home with choosing a direction toward it.": "Researchers distinguish the map sense, which estimates where the bird is, from compass systems that maintain the chosen heading.",
    "Young homing pigeons practice by circling near the loft.": "These orientation flights let them study local landmarks, exercise flight muscles, and expand their familiar area before longer releases.",
    "Racing pigeons are selectively bred descendants of the rock pigeon.": "Breeders have emphasized homing motivation, endurance, speed, and health over many generations, while training develops route experience.",
    "A racing pigeon is timed from its release point to its home loft.": "Because competitors return to different lofts, races calculate velocity from the measured distance and elapsed time rather than simply noting the first visible bird.",
    "Electronic leg bands can record a racing pigeon's arrival automatically.": "Modern timing systems identify a bird as it enters the loft, replacing older rubber-ring clocks that required manual handling.",
    "Pigeons can sustain fast flight over long distances.": "Speed depends on wind, route, conditioning, and strain, but trained homers can maintain tens of miles per hour for hours.",
    "A headwind changes both a pigeon's energy use and its route choices.": "Birds may adjust altitude or follow sheltered terrain to reduce the cost of adverse winds, while tailwinds can support faster travel.",
    "Pigeons alter wing shape from one part of a wingbeat to another.": "By spreading, flexing, and rotating feathers and joints, they tune lift and drag for climbing, cruising, turning, and landing.",
    "The soft fringes and flexible structure of feathers help control airflow over a pigeon's wing.": "Individual feathers overlap to form a continuous surface but can separate locally, allowing the wing to respond to changing air pressure.",
    "Pigeons molt and replace their feathers instead of keeping one set for life.": "Feathers wear from sunlight, abrasion, and flight. A staged molt preserves enough functioning plumage for the bird to keep flying.",
    "Domestic pigeons occur in hundreds of breeds.": "Human selection has produced dramatic differences in body size, feather ornaments, bill length, posture, color, and behavior from one ancestral species.",
    "Charles Darwin bred pigeons and discussed them in On the Origin of Species.": "He used the striking variety of domestic breeds to illustrate how selection acting over generations can produce large differences from common ancestry.",
    "Darwin argued that diverse domestic pigeon breeds descended from the rock pigeon.": "Crossbreeding, anatomy, behavior, and historical evidence supported a shared origin despite the extreme appearance of pouters, tumblers, and fantails.",
    "Fantail pigeons have been bred for an enlarged, fan-shaped tail.": "Selective breeding increased both the number and carriage of tail feathers, creating a display far more exaggerated than the rock pigeon's tail.",
    "Pouter pigeons are named for their unusually enlarged inflatable crop.": "They have been selected to hold the crop prominently during display, producing an upright silhouette unlike that of a typical feral pigeon.",
    "Jacobin pigeons have a hood of reversed feathers around the head.": "Their ornamental feather rosette results from selective breeding and can partially surround the face like a collar.",
    "Tumbler and roller pigeons were bred for distinctive aerial movements.": "Some strains perform backward somersaults or rolling sequences in flight, behaviors that breeders selected and intensified.",
    "Carrier pigeons and homing pigeons are not simply interchangeable breed names.": "The historic English Carrier is a tall ornamental breed, while modern message carrying and racing generally use specially bred homing pigeons.",
    "The genetic trait called spread can turn much of a pigeon's plumage uniformly dark.": "The Spread mutation redistributes dark pigment across feathers, often masking the wing-bar or checker pattern visible underneath.",
    "The familiar blue-bar pattern is close to the ancestral rock pigeon appearance.": "It combines a blue-gray body with two dark wing bars and a dark tail band, although domestic ancestry has introduced many other colors into feral flocks.",
    "Checker-patterned pigeons have extra dark markings on their wing shields.": "Genetic variants at a major color-pattern region produce bar, checker, and more heavily darkened appearances in domestic and feral pigeons.",
    "Some pigeon color traits are linked to sex chromosomes.": "Birds use Z and W sex chromosomes, with females typically ZW and males ZZ. This inheritance pattern lets breeders predict certain color outcomes from a pairing.",
    "Feathered feet in domestic pigeons can result from changes in limb-development genes.": "Research has linked foot feathering to altered activity of genes that normally help distinguish forelimb and hindlimb identity during development.",
    "Short-beaked pigeon breeds can carry developmental changes affecting skull shape.": "Selective breeding has modified craniofacial growth, giving some breeds bills and skull proportions very different from the ancestral form.",
    "Feral pigeon populations preserve a mixture of domestic color mutations.": "Escaped and released birds interbred in cities, which is why one flock can include blue-bar, checker, red, brown, white, and pied individuals.",
    "White pigeons released at ceremonies are usually domestic rock pigeons.": "They are often selectively bred homing pigeons rather than wild members of a separate \"white dove\" species, and trained birds return to their loft.",
    "Humans raised pigeons for food long before modern pigeon racing.": "Archaeological and written evidence shows a long relationship involving meat, manure, religion, sport, display, and communication.",
    "Large pigeon houses are called dovecotes or dovecots.": "These structures contain many nesting compartments and historically supplied estates with squabs and valuable fertilizer.",
    "Pigeon droppings were once collected as an important fertilizer.": "Their nitrogen-rich manure was valuable for crops, making access to productive dovecotes an economic asset.",
    "Pigeon manure was historically used in producing saltpeter for gunpowder.": "Nitrogen-rich waste could support the chemical processes used to obtain nitrates before industrial production made such collection unnecessary.",
    "Messenger pigeons carry messages toward home, not to any destination a sender chooses.": "To send a message, a bird first has to be transported away from its home loft; when released, its homing drive supplies the return route.",
    "Small message containers were commonly attached to a pigeon's leg.": "Lightweight capsules protected thin written notes without seriously interfering with flight, though other attachment methods were also tried.",
    "Cher Ami was a celebrated messenger pigeon of World War I.": "Serving with the U.S. Army Signal Corps in France, the bird delivered a message associated with rescuing surrounded American troops in October 1918.",
    "Cher Ami is preserved at the Smithsonian's National Museum of American History.": "After the pigeon's death in 1919, taxidermists preserved the body, which remains part of the museum's military-history collection.",
    "G.I. Joe was a pigeon credited with preventing an Allied bombing during World War II.": "In October 1943, the bird carried word that British troops had entered Colvi Vecchia, Italy, reaching command before aircraft attacked the town.",
    "G.I. Joe received the Dickin Medal for wartime service.": "The British veterinary charity PDSA awarded the medal, often described as an animal equivalent of the Victoria Cross, for the bird's 1943 mission.",
}

FACTS.extend(ADDITIONAL_FACT_DETAILS)
FACT_DETAILS.update(ADDITIONAL_FACT_DETAILS)


FALSE_CHOICES = [
    {
        "text": "Pigeons see roughly the same range of colors that humans do.",
        "correction": "Pigeons can see ultraviolet wavelengths in addition to colors visible to humans.",
    },
    {
        "text": "Newly hatched pigeon chicks are fed softened seeds from their first meal.",
        "correction": "Their first meals are nutrient-rich crop milk; seeds are introduced gradually as the chicks grow.",
    },
    {
        "text": "City pigeons evolved as a new urban species during the Industrial Revolution.",
        "correction": "City pigeons are feral descendants of domesticated rock pigeons, whose association with people began thousands of years earlier.",
    },
    {
        "text": "Pigeons recognize familiar people mainly by the color of their clothing.",
        "correction": "Experiments show that pigeons can distinguish human faces even when clothing cues are changed.",
    },
    {
        "text": "Military messenger pigeons were trained to fly between any two field stations on command.",
        "correction": "Messenger pigeons carried notes back to their home loft, so handlers first transported them away from home.",
    },
    {
        "text": "The green and purple sheen on a pigeon's neck comes from metallic pigments in the feathers.",
        "correction": "Microscopic feather structures create the shifting colors by reflecting and interfering with light.",
    },
    {
        "text": "Urban pigeons make a regular southward migration each autumn.",
        "correction": "Feral pigeons are generally resident birds and often remain near dependable food and nesting sites year-round.",
    },
    {
        "text": "Squabs begin following their parents on the ground about a week after hatching.",
        "correction": "Squabs remain in the nest for roughly four to six weeks and are close to adult size when they leave.",
    },
    {
        "text": "Male pigeons guard the nest while the female handles every incubation shift.",
        "correction": "Both parents incubate the eggs, commonly with the male taking a daytime shift.",
    },
    {
        "text": "Homing pigeons navigate by memorizing the road network around their loft.",
        "correction": "Roads can be familiar landmarks, but pigeons also use odor maps, the sun, magnetic information, and other visual features.",
    },
    {
        "text": "A pigeon flock follows the oldest bird as a permanent leader.",
        "correction": "Leadership is flexible, and coordinated turns emerge as birds respond rapidly to nearby flock members.",
    },
    {
        "text": "Domestic pigeon breeds descend from several wild pigeon species that were repeatedly crossbred.",
        "correction": "Evidence indicates that domestic pigeon breeds share a common ancestor in the rock pigeon, Columba livia.",
    },
]


ADDITIONAL_FALSE_CHOICE_DETAILS = {
    "The pale cere above a pigeon's bill is a salt gland used to remove excess minerals.": "The cere is fleshy tissue surrounding the nostrils; it is not a salt-excreting organ.",
    "A pigeon's crop grinds seeds before they enter the stomach.": "The crop mainly stores and softens food, while the muscular gizzard performs most mechanical grinding.",
    "Pigeons manufacture grit inside the gizzard as their food hardens.": "Grit consists of small mineral particles swallowed from the environment to help the gizzard crush food.",
    "The two dark bars on many pigeon wings mark males, while females have plain wings.": "Both sexes can show the blue-bar pattern, and plumage is generally unreliable for determining a rock pigeon's sex.",
    "A bright white cere reliably identifies an adult male pigeon.": "Cere appearance changes with age, breed, and condition, but it does not provide a dependable male-female distinction.",
    "A pigeon's iridescent neck becomes brighter each time the bird molts because pigment accumulates with age.": "Iridescence comes from feather microstructure, and new feathers replace old ones rather than accumulating pigment across molts.",
    "Pigeons produce their deepest coos by inflating the crop as a resonating air chamber.": "The syrinx produces the sound; an inflated crop is part of the display but is not the vocal organ.",
    "The nictitating membrane works like a contact lens that sharpens a pigeon's distance vision.": "The third eyelid protects and moistens the eye while remaining partly transparent.",
    "Pigeons bob their heads to improve balance by shifting body weight forward with each step.": "The hold-and-thrust motion primarily stabilizes the visual scene while the body moves.",
    "A pigeon standing still continues the same head-bobbing cycle used while walking.": "The characteristic bob is tied to movement relative to the surroundings and usually disappears when the bird is stationary.",
    "Pigeons have an external ear opening beneath each patch of iridescent neck feathers.": "Their ear openings are farther back on the sides of the head and are covered by specialized feathers.",
    "The red or orange iris of an adult pigeon functions as a built-in ultraviolet filter.": "Eye color reflects iris pigmentation; ultraviolet perception depends mainly on specialized photoreceptors and ocular filtering.",
    "Pigeons focus on nearby objects by changing the shape of the cornea alone.": "Bird eyes can adjust both the lens and cornea, giving pigeons powerful visual accommodation.",
    "The broad side placement of pigeon eyes eliminates binocular vision.": "Pigeons have a wide monocular field plus a narrower region of binocular overlap in front of the bill.",
    "Pigeons judge landing distance mainly with echoes produced by wingbeats.": "They rely strongly on vision and optic flow rather than echolocation when approaching a landing site.",
    "A pigeon's tail supplies most of the lift needed for level flight.": "The wings generate most lift and thrust; the tail contributes stability, steering, and braking.",
    "Wing clapping during takeoff is caused by loose primary feathers striking accidentally.": "Pigeons can deliberately clap their wings during display flights, and the sound is not simply a sign of damaged feathers.",
    "Pigeons lock their wings rigidly during turns and steer entirely with the tail.": "They reshape and move both wings asymmetrically while also using the tail to turn.",
    "A pigeon descends by stopping its wingbeats and dropping in a controlled glide.": "Pigeons commonly continue adjusting wingbeats, wing shape, body angle, and tail spread throughout descent and landing.",
    "Rock pigeons have waterproof plumage because their feathers contain a waxy pigment.": "Preening oil and tightly interlocking feather structure help condition and resist wetting; waterproofing does not come from a waxy color pigment.",
    "Pigeons replace all flight feathers simultaneously during an annual molt.": "Flight feathers are replaced in stages so the bird retains enough wing surface to keep flying.",
    "The white powder sometimes visible on pigeon feathers is dried crop milk.": "Feather dust comes from specialized plumage and normal feather wear, not food produced in the crop.",
    "A pigeon's body cools primarily through sweat glands beneath its wings.": "Pigeons lack human-like sweat glands and cool themselves through panting, behavior, and heat loss from less-feathered areas.",
    "Holding one wing away from the body is a courtship signal used exclusively by females.": "A pigeon may hold its wings away from the body to release heat, although posture must be interpreted in context.",
    "Pigeons lower their body temperature to match the air whenever they sleep.": "They remain warm-blooded and regulate a high body temperature, though modest nighttime changes can occur.",
    "Tucking the bill under a wing lets a sleeping pigeon breathe pre-warmed air through its feathers.": "The head is usually tucked into back or shoulder feathers mainly to reduce exposed surface and conserve heat.",
    "Pigeons sleep continuously from sunset until sunrise when undisturbed.": "Their sleep occurs in multiple bouts and can include daytime naps and nighttime interruptions.",
    "A pigeon's rapid heartbeat is generated by two small hearts, one serving each wing.": "Pigeons have one four-chambered heart that supplies the entire body.",
    "Hollow pigeon bones are empty tubes with no internal reinforcement.": "Many bird bones contain internal struts and complex architecture that combine low mass with strength.",
    "Every bone in a pigeon's skeleton is hollow to reduce weight.": "Some bones are pneumatic, while others are solid or contain marrow depending on their function.",
    "Air sacs store extra oxygen that pigeons absorb after they finish flying.": "Air sacs act mainly as bellows that move air through the lungs; gas exchange occurs primarily in lung tissue.",
    "A pigeon's lungs expand and contract like balloons inside the chest.": "Bird lungs are relatively rigid, while air sacs expand and contract to maintain airflow.",
    "Pigeons exhale used air directly from the lungs without it passing through air sacs.": "Air follows a multi-stage route involving posterior and anterior air sacs before leaving the body.",
    "The keel of a pigeon's breastbone functions as a counterweight for the tail.": "The keel provides a broad attachment surface for the powerful muscles that move the wings.",
    "Pigeons have a second set of ribs that unfolds during strenuous flight.": "Their rib cage includes specialized joints and projections, but no hidden second set of ribs.",
    "A pigeon chews soft food with ridges along the inside of its bill.": "Pigeons do not chew; food is swallowed and later processed by the digestive tract and gizzard.",
    "The tongue pumps water into a pigeon's crop with a piston-like motion.": "Pigeons can drink continuously using coordinated suction and swallowing while the bill remains in water.",
    "Pigeons drink through their nostrils when the bill is submerged.": "Water enters through the mouth; the nostrils remain respiratory openings near the bill's base.",
    "Crop milk is a liquid secretion delivered through pores in a parent's bill.": "It is made of nutrient-rich cells shed from the crop lining and is regurgitated into the chick's mouth.",
    "Crop milk contains lactose because it serves the same function as mammalian milk.": "Despite the name, pigeon crop milk is not produced by mammary glands and does not depend on lactose.",
    "Female pigeons begin producing crop milk before males join the nest.": "Hormonal changes stimulate crop-milk production in both parents around hatching.",
    "Parent pigeons collect crop milk from other flock members when feeding twins.": "Each parent produces crop milk in its own crop and feeds it directly to the squabs.",
    "Squabs hatch with a full coat of waterproof down that lets them regulate temperature.": "Newly hatched squabs have sparse down and depend heavily on their parents for warmth.",
    "A squab's eyes open before it breaks through the eggshell.": "Squabs hatch with closed or partly closed eyes that open during early development.",
    "Young pigeons learn to fly before their contour feathers finish growing.": "They remain in the nest until substantially feathered and close to adult size, then begin flying.",
    "Juvenile pigeons have brighter neck iridescence than adults to encourage parental feeding.": "Young pigeons generally have duller plumage and develop stronger iridescence as adult feathers grow.",
    "Pigeon parents recognize their chicks by unique feather colors at hatching.": "Hatchlings have little developed plumage; location, calls, movements, and close contact help guide parental care.",
    "A pigeon pair divides a two-egg clutch so each parent raises one chick.": "Both parents incubate the clutch and feed both squabs.",
    "The second egg in a pigeon clutch routinely hatches a week after the first.": "Eggs are laid roughly a day or two apart and usually hatch within a relatively short interval.",
    "White pigeon eggs turn gray shortly before hatching as a signal to the parents.": "The shell may become soiled or show signs of pipping, but it has no normal color-change signal.",
    "Pigeon eggs take about one month to hatch because city nests are shaded.": "Rock pigeon incubation generally lasts about 17 to 19 days.",
    "Male pigeons incubate at night because their darker feathers absorb more heat.": "Pairs commonly divide shifts with the female incubating overnight and the male covering part of the day.",
    "A pair builds a fresh woven nest for every egg it lays.": "Pigeon nests are simple platforms and are often reused and enlarged for later clutches.",
    "Pigeons weave grass into deep bowl-shaped nests to hide white eggs.": "Rock pigeons typically make shallow stick platforms on sheltered ledges or in cavities.",
    "Nest droppings are carried away in small membrane sacs like those of songbirds.": "Pigeon squabs do not produce the neat fecal sacs typical of many songbirds, so nest material can accumulate.",
    "Feral pigeons avoid nesting above the fifth floor because thin air impairs egg development.": "They can nest high on buildings when suitable sheltered ledges and access routes are available.",
    "Pigeons choose metal ledges because the metal's magnetic field guides chicks home.": "They select ledges mainly for shelter, stability, access, and resemblance to ancestral cliff sites.",
    "Pigeon pairs maintain exclusive feeding territories several city blocks wide.": "They defend the immediate nest area more strongly and commonly share feeding places with a flock.",
    "A male's circular courtship dance maps the boundary of the pair's future territory.": "Bowing, turning, cooing, and crop inflation advertise and court a prospective mate.",
    "Courtship feeding transfers crop milk to the female so she can form eggshells.": "It is regurgitated food that helps reinforce the pair bond and resembles later chick-feeding behavior.",
    "Pigeons select mates by matching identical wing-bar patterns.": "Mate choice involves behavior, condition, familiarity, and social interaction rather than a rule requiring matching plumage.",
    "Once paired, pigeons refuse to form a new bond if a mate disappears.": "Pairs can be long-lasting, but a surviving bird may form a new bond after losing a mate.",
    "A pigeon's bowing display is an apology used after losing a fight.": "Repeated bowing and cooing are most strongly associated with courtship and territorial display.",
    "Tail dragging during courtship spreads scent from a gland at the tail tip.": "The tail is a visual part of the display; pigeons do not mark courtship routes with a tail-tip scent gland.",
    "The loud slap heard when pigeons take off is their feet striking the tail feathers.": "Rapid wingbeats or deliberate wing claps produce the sound.",
    "Pigeons coo with the bill wide open to project sound farther.": "Many pigeon coos are produced with the bill largely closed while the throat and crop region visibly move.",
    "Each pigeon has one universal coo that changes meaning solely through volume.": "Pigeons use different rhythms, sequences, postures, and contexts in courtship, nest, and alarm communication.",
    "Squab squeaks are ultrasonic and become audible to humans as the chick grows.": "Young pigeons make soft calls within the human hearing range.",
    "Flock rank is determined permanently by whichever pigeon fledged first that year.": "Social rank emerges from repeated interactions and can vary with individuals and circumstances.",
    "Pigeons settle disputes by comparing the ultraviolet brightness of their feet.": "Threat posture, pecking, chasing, prior experience, and social relationships shape conflicts.",
    "The bird at the center of a pigeon flock sets the direction for every turn.": "Directional influence is distributed through flexible leadership and rapid local responses.",
    "Flock leaders are selected by body size before each flight.": "Some birds influence routes more often because of navigation tendencies and experience, not a formal size-based selection.",
    "Homing pigeons inherit a complete map of the region around their birth loft.": "They inherit useful sensory abilities but learn local odors, landmarks, and routes through experience.",
    "A pigeon released in an unfamiliar place waits to see another pigeon fly toward home.": "A lone homer can orient independently by combining several environmental cues.",
    "The sun compass gives pigeons the distance to their loft as well as direction.": "A sun compass helps maintain direction; separate map information is needed to estimate where home lies.",
    "Pigeons read Earth's magnetic field through iron particles concentrated in the beak's cere.": "Magnetic sensing remains an active research area, and a simple cere-based iron compass has not been established as the full mechanism.",
    "Magnetic storms erase a homing pigeon's learned visual memories for several days.": "Geomagnetic disturbance may affect orientation under some conditions, but it does not wipe stored landmark memories.",
    "Regional odors tell a pigeon its exact latitude and longitude.": "Odor mixtures may provide broad directional map information rather than geographic coordinates.",
    "Homing pigeons smell the unique odor of their own loft from hundreds of miles away.": "The odor-map hypothesis involves learned regional gradients, not simply following one home scent across the entire route.",
    "Cloud cover prevents homing pigeons from orienting until the sun reappears.": "Clouds can remove a direct sun cue, but pigeons can switch to odors, magnetic information, landmarks, and polarized-light cues.",
    "Road-following pigeons use painted lane markings as compass lines.": "Experienced birds may follow the overall geometry of familiar roads and other landscape features.",
    "Young pigeons circle the loft to imprint on the faces of their handlers.": "Orientation flights mainly build knowledge of local landmarks and develop flight skill.",
    "A racing pigeon is declared the winner when judges first see it above the loft.": "Race timing ends when the bird is officially recorded at or inside its home loft.",
    "Pigeon races rank birds by elapsed time without adjusting for loft location.": "Officials calculate velocity using each bird's measured route distance and arrival time.",
    "Electronic racing bands transmit a continuous GPS route by satellite.": "Standard timing bands identify the bird when it crosses a loft sensor; they do not necessarily track its full route.",
    "Racing pigeons are fed during flight from miniature seed capsules attached to the leg.": "They carry their own energy reserves and are conditioned and fed before and after a race.",
    "A tailwind makes every racing route equally fast regardless of direction.": "Wind direction and strength interact with the bird's course, terrain, and altitude, helping some routes more than others.",
    "Pigeon breeds with larger ornamental tails are naturally faster racers.": "Exaggerated fancy traits are not racing adaptations; racing homers are selected for navigation, endurance, and speed.",
    "Fantails spread 12 feathers more widely than other pigeons but have the same tail structure.": "Selective breeding often gives fantails many more tail feathers and a strongly altered tail carriage.",
    "Pouters enlarge their chest by filling the lungs with extra air.": "Their conspicuous globe is an enlarged, inflated crop rather than expanded lungs.",
    "A Jacobin pigeon's hood is made of extra-long ear feathers.": "It is a rosette of reversed neck feathers selectively bred to surround the head.",
    "Roller pigeons perform somersaults because their tail briefly blocks airflow to the wings.": "The rolling behavior has a heritable neurological and behavioral basis intensified by selective breeding.",
    "The English Carrier is the breed used for most modern long-distance pigeon races.": "Despite its name, the English Carrier is mainly an ornamental breed; modern races use racing homers.",
    "Blue-bar pigeons were created by crossing domestic pigeons with blue jays.": "Blue-bar is an ancestral rock pigeon color pattern produced within pigeon genetics.",
    "Checker markings appear when dark feathers wear through a pale outer coating.": "Checker is a genetically influenced plumage pattern present as feathers grow.",
    "Dovecotes were built mainly as medieval weather stations because pigeons flew before storms.": "Dovecotes housed breeding pigeons for squabs, manure, status, and other practical uses.",
    "Historic pigeon manure was valuable chiefly because it repelled crop-eating birds.": "Its high nitrogen content made it useful as fertilizer and as a nitrate source.",
    "Messenger capsules were tied to both wings to keep a pigeon balanced.": "Lightweight messages were commonly carried in a small capsule attached to one leg.",
    "Cher Ami carried the first public news that World War I had ended.": "Cher Ami is celebrated for delivering a battlefield message linked to the rescue of surrounded U.S. troops in October 1918.",
    "G.I. Joe warned Allied commanders that enemy tanks had entered Rome.": "G.I. Joe carried word that British troops had taken Colvi Vecchia before an Allied bombing mission reached the town.",
}

FALSE_CHOICES.extend(
    {"text": text, "correction": correction}
    for text, correction in ADDITIONAL_FALSE_CHOICE_DETAILS.items()
)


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
    {
        "title": "Pigeon in Baku",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Dove%20Baku.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Dove_Baku.jpg",
    },
    {
        "title": "Pigeon in the rain",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Dove%20in%20rain.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Dove_in_rain.jpg",
    },
    {
        "title": "Pigeon on a plaza",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Dove%20on%20plaza.JPG?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Dove_on_plaza.JPG",
    },
    {
        "title": "Pigeon portrait",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Dove%20pose%201.JPG?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Dove_pose_1.JPG",
    },
    {
        "title": "White feral pigeon",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Dove%20white.JPG?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Dove_white.JPG",
    },
    {
        "title": "Pigeons resting on a pipe",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Doves%20in%20and%20on%20a%20Pipe.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Doves_in_and_on_a_Pipe.jpg",
    },
    {
        "title": "Three street pigeons",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Drei%20Stra%C3%9Fentauben.JPG?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Drei_Stra%C3%9Fentauben.JPG",
    },
    {
        "title": "Female feral pigeon",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Female%20feral%20pigeon.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Female_feral_pigeon.jpg",
    },
    {
        "title": "Feral pigeon head close-up",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Feral%20pigeon%20%28Columba%20livia%20domestica%29%20head%20close-up.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Feral_pigeon_(Columba_livia_domestica)_head_close-up.jpg",
    },
    {
        "title": "Pigeon feeding squabs",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Feral%20Pigeon%20feeding%20squabs%2C%20Lithuania.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Feral_Pigeon_feeding_squabs,_Lithuania.jpg",
    },
    {
        "title": "Feral pigeon in Victoria",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Feral%20pigeon%20in%20Redan%2C%20Victoria.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Feral_pigeon_in_Redan,_Victoria.jpg",
    },
    {
        "title": "Feral pigeon profile",
        "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Feral%20pigeon%20profile.jpg?width=1400",
        "credit": "Wikimedia Commons",
        "source": "https://commons.wikimedia.org/wiki/File:Feral_pigeon_profile.jpg",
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
        "fact_number": fact_index + 1,
        "fact_count": len(FACTS),
        "photo": PHOTOS[photo_index],
        "choices": get_daily_choices(current_date, fact),
    }


@app.get("/")
def index():
    try:
        debug_offset = int(request.args.get("debug", 0))
    except ValueError:
        debug_offset = 0

    debug_date = date.today() + timedelta(days=debug_offset)
    return render_template(
        "index.html",
        entry=get_daily_entry(debug_date),
        debug_offset=debug_offset,
    )
