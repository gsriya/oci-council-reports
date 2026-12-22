"""Load sample reports so a demo or workshop starts with data."""
from . import store
from .classify import classify

SAMPLES = [
    ("Deep pothole outside the primary school, a child fell off her bike", "Deptford"),
    ("Pothole on Evelyn Street getting bigger", "Deptford"),
    ("Mattress and bags dumped in the alley behind the shops", "New Cross"),
    ("Fly-tipping again next to the recycling bins", "New Cross"),
    ("Street light out on the footpath, very dark at night", "Brockley"),
    ("Exposed wire sparking at the base of a lamp post", "Brockley"),
    ("Graffiti sprayed on the library wall", "Lewisham Central"),
    ("Blocked drain, water flooding house basement", "Catford"),
    ("Loud music from a party every weekend", "Catford"),
    ("The bench in the park is broken", "Lewisham Central"),
]

if __name__ == "__main__":
    for text, ward in SAMPLES:
        store.add(text, ward, classify(text))
    print(f"loaded {len(SAMPLES)} sample reports")
