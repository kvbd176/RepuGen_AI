import re


def parse_sections(text: str):

    sections = []

    current_heading = "Introduction"
    current_content = []

    lines = text.splitlines()

    for line in lines:

        heading = re.match(r"^#+\s+(.*)", line)

        if heading:

            if current_content:

                sections.append(
                    {
                        "heading": current_heading,
                        "content": "\n".join(current_content).strip()
                    }
                )

            current_heading = heading.group(1).strip()

            current_content = []

        else:

            current_content.append(line)

    if current_content:

        sections.append(
            {
                "heading": current_heading,
                "content": "\n".join(current_content).strip()
            }
        )

    return sections