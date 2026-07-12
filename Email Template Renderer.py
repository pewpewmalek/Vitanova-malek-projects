import re

def render_template(template_path: str, context: dict) -> str:
    with open(template_path, "r", encoding="utf-8") as f:
        html = f.read()
    tokens = re.findall(r"\{\{([^}]+)\}\}", html)
    for token in tokens:
        key = token.strip()
        if key not in context:
            raise ValueError(f"Unresolved token: {{{{{key}}}}}")
        html = html.replace(f"{{{{{token}}}}}", str(context[key]))
    return html

if __name__ == "__main__":
    with open("test.html", "w") as f:
        f.write("<p>Hello {{author_name}}</p>")
    print(render_template("test.html", {"author_name": "Dr. Smith"}))
