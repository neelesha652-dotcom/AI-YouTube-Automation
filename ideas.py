
niche = input("Enter your YouTube niche: ")

templates = [
    "Top 10 Facts About {}",
    "The Untold Story of {}",
    "5 Things You Should Know About {}",
    "The Future of {}",
    "Amazing Facts About {}"
]

print("\nYour YouTube Video Ideas:\n")

for i, template in enumerate(templates, 1):
    print(f"{i}. {template.format(niche)}")
