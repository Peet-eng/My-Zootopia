import json


def load_data(file_path):
    with open(file_path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def serialize_animal(animal):
    output = '<li class="cards__item">\n'
    characteristics = animal.get("characteristics", {})

    if "name" in animal:
        output += f'<div class="card__title">{animal["name"]}</div>\n'

    output += '<p class="card__text">\n'

    if "diet" in characteristics:
        output += f'<strong>Diet:</strong> {characteristics["diet"]}<br/>\n'

    if animal.get("locations"):
        output += f'<strong>Location:</strong> {animal["locations"][0]}<br/>\n'

    if "type" in characteristics:
        output += f'<strong>Type:</strong> {characteristics["type"]}<br/>\n'

    output += "</p>\n"
    output += "</li>\n"

    return output


def main():
    animals_data = load_data("animals_data.json")
    output = ""

    for animal in animals_data:
        output += serialize_animal(animal)

    with open("animals_template.html", "r", encoding="utf-8") as file:
        template = file.read()

    html_output = template.replace("__REPLACE_ANIMALS_INFO__", output)

    with open("animals.html", "w", encoding="utf-8") as file:
        file.write(html_output)


if __name__ == "__main__":
    main()