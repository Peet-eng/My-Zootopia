
import json
from html import escape


def load_data(file_path):
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def serialize_animal(animal):
    output = '<li class="cards__item">\n'
    characteristics = animal.get("characteristics", {})

    if animal.get("name"):
        output += f'<div class="card__title">{escape(animal["name"])}</div>\n'

    output += '<ul class="card__text animal-details">\n'

    fields = [
        ("Diet", characteristics.get("diet")),
        ("Location", ", ".join(animal.get("locations", []))),
        ("Type", characteristics.get("type")),
        ("Skin type", characteristics.get("skin_type")),
        ("Lifespan", characteristics.get("lifespan")),
        ("Habitat", characteristics.get("habitat")),
        ("Color", characteristics.get("color")),
        ("Weight", characteristics.get("weight")),
    ]

    for label, value in fields:
        if value:
            output += (
                '<li class="animal-detail">'
                f'<strong>{label}:</strong> {escape(str(value))}</li>\n'
            )

    output += "</ul>\n"
    output += "</li>\n"

    return output


def select_animals(animals_data):
    skin_types = set()

    for animal in animals_data:
        skin_type = animal.get("characteristics", {}).get("skin_type")

        if skin_type:
            skin_types.add(skin_type)

    print("Available skin types:", ", ".join(sorted(skin_types)))
    print("Enter All to display every animal.")

    while True:
        selected_skin = input("Choose a skin type: ").strip().lower()

        if selected_skin == "all":
            return animals_data

        if selected_skin in {skin.lower() for skin in skin_types}:
            return [
                animal for animal in animals_data
                if animal.get("characteristics", {}).get(
                    "skin_type", ""
                ).lower() == selected_skin
            ]

        print("Invalid skin type. Please try again.")


def main():
    animals_data = load_data("animals_data.json")
    animals_data = select_animals(animals_data)

    output = ""

    for animal in animals_data:
        output += serialize_animal(animal)

    with open("animals_template.html", "r", encoding="utf-8") as file:
        template = file.read()

    css = """
    <style>
        .animal-details {
            list-style: none;
            padding-left: 0;
            margin: 0;
        }

        .animal-detail {
            padding: 5px 0;
            border-bottom: 1px solid #e5e5e5;
        }

        .animal-detail:last-child {
            border-bottom: none;
        }
    </style>
    """

    template = template.replace("</head>", css + "\n</head>", 1)

    html_output = template.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as file:
        file.write(html_output)

    print("Website generated successfully: animals.html")


if __name__ == "__main__":
    main()
