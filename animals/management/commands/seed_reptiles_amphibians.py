from django.core.management.base import BaseCommand

from animals.models import Animal

# (name, scientific_name, slug, summary, description, continent, habitat, diet, status)
ANIMALS = [
    # Reptiles (Komodo Dragon already added manually)
    ("Green Iguana", "Iguana iguana", "green-iguana",
     "A large, tree-dwelling lizard with a spiny crest.",
     "Green iguanas spend most of their time in trees near water and will drop into the water to escape danger. They are strong swimmers. Their color can range from bright green to gray or orange as they age.",
     "South America", "Tropical rainforest canopy near rivers", "Herbivore (leaves, flowers, fruit)", "Least concern"),
    ("Aldabra Giant Tortoise", "Aldabrachelys gigantea", "aldabra-giant-tortoise",
     "One of the largest and longest-lived tortoises on Earth.",
     "These tortoises can weigh over 200 kg and live well over 100 years. They roam grassy flats and often rest in shade or mud to stay cool. They are native to Aldabra Atoll in the Indian Ocean.",
     "Africa", "Grassland, scrub, and mangrove", "Herbivore (grasses, leaves, woody plants)", "Vulnerable"),
    ("Ball Python", "Python regius", "ball-python",
     "A small, docile python that curls into a ball when threatened.",
     "Ball pythons are nocturnal constrictors that grow up to about 1.5 meters. When frightened they tuck their head into a tight coil. They use heat-sensing pits on their lips to find warm-blooded prey.",
     "Africa", "Grassland, savanna, and open forest", "Carnivore (rodents and small birds)", "Near Threatened"),
    ("Nile Crocodile", "Crocodylus niloticus", "nile-crocodile",
     "Africa's largest freshwater predator.",
     "Nile crocodiles can exceed 5 meters in length and are expert ambush hunters. Mothers guard their nests and carry hatchlings to the water in their mouths. They can go months between large meals.",
     "Africa", "Rivers, lakes, and swamps", "Carnivore (fish, zebra, wildebeest, birds)", "Least concern"),
    # Amphibians
    ("Red-Eyed Tree Frog", "Agalychnis callidryas", "red-eyed-tree-frog",
     "A bright green frog with bulging red eyes and orange feet.",
     "During the day these frogs sleep on leaves with their eyes shut and legs tucked in to stay hidden. If startled, they flash their red eyes and colorful sides to confuse predators. They lay eggs on leaves above ponds.",
     "North America", "Tropical rainforest near ponds", "Carnivore (crickets, flies, moths)", "Least concern"),
    ("Blue Poison Dart Frog", "Dendrobates tinctorius azureus", "blue-poison-dart-frog",
     "A small, vivid blue frog with dark spots.",
     "The bright color warns predators that the frog is toxic in the wild. Its toxins come from the insects it eats there, so frogs in zoos are harmless. Each frog has a unique spot pattern.",
     "South America", "Humid forest and forest-edge clearings", "Insectivore (ants, termites, small beetles)", "Vulnerable"),
    ("Axolotl", "Ambystoma mexicanum", "axolotl",
     "A permanently aquatic salamander with feathery external gills.",
     "Axolotls keep their larval features, including gills, for their whole lives. They can regrow lost limbs and even parts of their organs. In the wild they are found only in a small area near Mexico City.",
     "North America", "Freshwater lakes and canals", "Carnivore (worms, insects, small fish)", "Critically endangered"),
    ("Chinese Giant Salamander", "Andrias davidianus", "chinese-giant-salamander",
     "The largest amphibian in the world.",
     "These salamanders can reach nearly 2 meters long and live over 50 years. They live in cold, clear mountain streams and breathe mostly through their skin. Habitat loss and overharvesting have caused severe declines.",
     "Asia", "Cold, fast-flowing mountain streams", "Carnivore (fish, crabs, frogs, insects)", "Critically endangered"),
    ("Fire Salamander", "Salamandra salamandra", "fire-salamander",
     "A black salamander with bold yellow markings.",
     "Fire salamanders are mostly nocturnal and come out on damp nights. Their yellow and black pattern warns predators that they produce toxins from glands in their skin. Females give birth to live larvae in streams.",
     "Europe", "Damp deciduous forest near streams", "Carnivore (slugs, worms, insects)", "Least concern"),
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
    help = "Add the sample reptiles and amphibians (safe to run more than once)."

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
