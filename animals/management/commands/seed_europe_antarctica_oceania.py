from django.core.management.base import BaseCommand

from animals.models import Animal

# (name, scientific_name, slug, summary, description, continent, habitat, diet, status)
ANIMALS = [
    # ---------- Europe ----------
    ("Brown Bear", "Ursus arctos", "brown-bear",
     "One of Europe's largest land predators, found in forests and mountains.",
     "Brown bears are powerful, adaptable omnivores that spend much of the year feeding on plants, berries, and fish. They sleep through the coldest months in dens. Europe's largest populations live in the Carpathian Mountains and Scandinavia.",
     "Europe", "Mountain forests and woodland", "Omnivore (berries, roots, fish, small mammals)", "Least concern"),
    ("European Bison", "Bison bonasus", "european-bison",
     "Europe's heaviest land animal, saved from extinction by breeding programs.",
     "European bison, also called wisent, disappeared from the wild in the early 1900s. Zoo breeding programs brought them back, and herds now roam protected forests in Poland and nearby countries. They browse on leaves and bark as well as grass.",
     "Europe", "Deciduous and mixed forest", "Herbivore (grasses, leaves, bark)", "Near Threatened"),
    ("Red Fox", "Vulpes vulpes", "red-fox",
     "A clever, adaptable canine with a bushy white-tipped tail.",
     "Red foxes live almost everywhere in Europe, from forests to farmland and even city parks. They hunt mostly at dusk and dawn, using sharp hearing to find small animals under grass or snow. They pounce from above to catch prey.",
     "Europe", "Woodland, farmland, and towns", "Omnivore (rodents, birds, fruit, insects)", "Least concern"),
    ("Eurasian Lynx", "Lynx lynx", "eurasian-lynx",
     "A secretive wild cat with tufted ears and a short tail.",
     "Eurasian lynx are the largest wild cats in Europe. Their thick winter coats and wide, furry paws help them move over snow. They are solitary ambush hunters, mostly active at night.",
     "Europe", "Dense forest and rocky mountains", "Carnivore (roe deer, hares, grouse)", "Least concern"),
    ("Eurasian Eagle-Owl", "Bubo bubo", "eurasian-eagle-owl",
     "One of the largest owls in the world, with bright orange eyes.",
     "Eagle-owls have a wingspan of up to 1.8 meters and hunt silently at night. Their feathered ear tufts and orange eyes make them easy to recognize. They nest on cliffs, in quarries, and in old tree nests.",
     "Europe", "Rocky cliffs, forest edges, and quarries", "Carnivore (rabbits, rodents, birds, hedgehogs)", "Least concern"),
    ("European Hedgehog", "Erinaceus europaeus", "european-hedgehog",
     "A small, spiny mammal that curls into a ball when threatened.",
     "A hedgehog has up to 7,000 spines and rolls into a tight ball to protect itself. It feeds at night on insects and worms, and hibernates through the winter. Roads and habitat loss have reduced its numbers.",
     "Europe", "Hedgerows, gardens, and woodland edges", "Insectivore (beetles, worms, slugs, caterpillars)", "Near Threatened"),

    # ---------- Antarctica ----------
    ("Adelie Penguin", "Pygoscelis adeliae", "adelie-penguin",
     "A small, tuxedo-patterned penguin that breeds along the Antarctic coast.",
     "Adelie penguins build nests out of pebbles and will steal stones from neighbors. They slide across the ice on their bellies, called tobogganing, to move quickly. They feed mainly on krill in the cold Southern Ocean.",
     "Antarctica", "Rocky coasts and sea ice", "Carnivore (krill, small fish)", "Least concern"),
    ("Chinstrap Penguin", "Pygoscelis antarcticus", "chinstrap-penguin",
     "A penguin named for the thin black band under its head.",
     "Chinstrap penguins nest in huge noisy colonies on rocky slopes and icebergs. They are excellent swimmers and can dive over 70 meters to hunt krill. Their calls help partners find each other in crowded colonies.",
     "Antarctica", "Rocky islands, icebergs, and open ocean", "Carnivore (krill, small fish)", "Least concern"),
    ("Leopard Seal", "Hydrurga leptonyx", "leopard-seal",
     "A spotted top predator of the Antarctic seas.",
     "Leopard seals have a long, powerful body and a wide head with strong jaws. They hunt penguins, fish, and other seals, and also strain krill through their teeth. They spend much of their time alone on drifting pack ice.",
     "Antarctica", "Pack ice and cold coastal waters", "Carnivore (penguins, fish, krill, seals)", "Least concern"),
    ("Weddell Seal", "Leptonychotes weddellii", "weddell-seal",
     "The southernmost breeding mammal on Earth.",
     "Weddell seals live under and around the sea ice, using their teeth to keep breathing holes open. They can dive for over 600 meters and stay underwater for more than an hour. They make eerie whistles and trills that can be heard through the ice.",
     "Antarctica", "Fast ice and cold coastal waters", "Carnivore (fish, squid)", "Least concern"),
    ("Southern Elephant Seal", "Mirounga leonina", "southern-elephant-seal",
     "The largest seal on Earth, named for the male's trunk-like nose.",
     "Adult males can weigh over 3,000 kg and fight for beach space during the breeding season. Elephant seals dive deep, often more than 1,000 meters, to hunt squid and fish. They live on Antarctic and sub-Antarctic shores.",
     "Antarctica", "Beaches, islands, and open ocean", "Carnivore (squid, fish)", "Least concern"),
    ("Snow Petrel", "Pagodroma nivea", "snow-petrel",
     "A pure white seabird that nests farther south than almost any other bird.",
     "Snow petrels have snowy white feathers with dark eyes and bills, making them nearly invisible against ice. They nest in rock crevices, sometimes hundreds of kilometers inland. They can spit stomach oil to defend themselves.",
     "Antarctica", "Ice cliffs, rocky ridges, and pack ice", "Carnivore (fish, krill, squid)", "Least concern"),

    # ---------- Oceania ----------
    ("Koala", "Phascolarctos cinereus", "koala",
     "A sleepy, tree-dwelling marsupial that eats mostly eucalyptus leaves.",
     "Koalas sleep up to 20 hours a day because their leafy diet gives them very little energy. They have sharp claws and a rough pad on each paw for gripping branches. Baby koalas, called joeys, ride on their mothers' backs after leaving the pouch.",
     "Oceania", "Eucalyptus forest and woodland", "Herbivore (eucalyptus leaves)", "Vulnerable"),
    ("Tasmanian Devil", "Sarcophilus harrisii", "tasmanian-devil",
     "A stocky marsupial with a famously loud bite and growl.",
     "Tasmanian devils are the largest meat-eating marsupials alive. They have one of the strongest bites for their size and eat nearly everything, including bones. A contagious cancer has caused their numbers to drop sharply, and conservation programs are helping.",
     "Oceania", "Forest, scrubland, and coastal heath", "Carnivore (carrion, small mammals, birds)", "Endangered"),
    ("Common Wombat", "Vombatus ursinus", "common-wombat",
     "A sturdy burrowing marsupial known for its cube-shaped droppings.",
     "Wombats dig long burrows with strong claws and use them to rest during the day. Their droppings are cube-shaped, which keeps them from rolling away and helps mark territory. They graze on tough grasses and roots at night.",
     "Oceania", "Forest, heath, and mountain slopes", "Herbivore (grasses, roots, bark)", "Least concern"),
    ("Platypus", "Ornithorhynchus anatinus", "platypus",
     "An egg-laying mammal with a duck-like bill and a beaver-like tail.",
     "The platypus is one of the few mammals that lay eggs. It hunts underwater with its eyes closed, using its sensitive bill to detect the tiny electric signals of prey. Males have a venomous spur on each back leg.",
     "Oceania", "Freshwater rivers, streams, and lakes", "Carnivore (insect larvae, shrimp, worms)", "Near Threatened"),
    ("Brown Kiwi", "Apteryx mantelli", "brown-kiwi",
     "A flightless, nocturnal bird that is a national symbol of New Zealand.",
     "Kiwis cannot fly and have tiny wings hidden under shaggy, hair-like feathers. Their nostrils are at the tip of their long bill, which they use to sniff out worms underground. A kiwi egg is huge compared with the bird's body.",
     "Oceania", "Native forest and scrubland", "Omnivore (worms, insects, fallen fruit)", "Vulnerable"),
    ("Southern Cassowary", "Casuarius casuarius", "southern-cassowary",
     "A large, flightless rainforest bird with a bright blue neck and a bony crest.",
     "Cassowaries can grow 1.7 meters tall and run quickly through thick forest. They swallow whole fruits and spread seeds across the rainforest, which makes them important to the ecosystem. Males incubate the eggs and raise the chicks alone.",
     "Oceania", "Tropical rainforest", "Herbivore (fallen fruit, fungi, seeds)", "Least concern"),
]


def resolve_status(label):
    """Match a human label like 'Least concern' to the model's stored choice value."""
    field = Animal._meta.get_field("conservation_status")
    wanted = label.strip().lower()
    for value, display in field.flatchoices:
        if str(display).strip().lower() == wanted or str(value).strip().lower() == wanted:
            return value
    return field.get_default() or label


class Command(BaseCommand):
    help = "Add sample animals for Europe, Antarctica, and Oceania (safe to run more than once)."

    def handle(self, *args, **options):
        created = 0
        for (name, sci, slug, summary, desc, continent, habitat, diet, status) in ANIMALS:
            _, was_created = Animal.objects.update_or_create(
                slug=slug,
                defaults={
                    "name": name,
                    "scientific_name": sci,
                    "summary": summary,
                    "description": desc,
                    "continent": continent,
                    "habitat": habitat,
                    "diet": diet,
                    "conservation_status": resolve_status(status),
                },
            )
            created += was_created
        self.stdout.write(self.style.SUCCESS(
            f"Done: {created} added, {len(ANIMALS) - created} updated."
        ))
