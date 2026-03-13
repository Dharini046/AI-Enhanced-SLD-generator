from gemini_to_json.utils import save_json, clean_text

def parse_description(description):
    """
    Convert a human-language SLD description to a Python dictionary (JSON-ready).
    Example: "Generator connected to transformer and breaker."
    """
    description = clean_text(description)
    connections = description.split("connected to")
    sld_json = {"nodes": [], "connections": []}

    # Add nodes
    for part in connections:
        parts = [p.strip() for p in part.split("and")]
        for p in parts:
            if p not in sld_json["nodes"]:
                sld_json["nodes"].append(p)

    # Add edges
    for i in range(len(sld_json["nodes"]) - 1):
        sld_json["connections"].append({
            "from": sld_json["nodes"][i],
            "to": sld_json["nodes"][i+1]
        })

    return sld_json

def convert_to_json(description, output_file="sld.json"):
    sld_data = parse_description(description)
    save_json(sld_data, output_file)
    return sld_data
