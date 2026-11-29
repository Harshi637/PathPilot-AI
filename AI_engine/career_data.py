
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
CAREER_FILE = BASE_DIR / "data" / "career_catalog.json"


def load_career_catalog():
    with open(CAREER_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def get_domains():
    catalog = load_career_catalog()
    return list(catalog["domains"].keys())


def get_roles(domain=None):
    catalog = load_career_catalog()

    if domain:
        return list(
            catalog["domains"].get(domain, {}).get("roles", {}).keys()
        )

    roles = []

    for domain_data in catalog["domains"].values():
        roles.extend(domain_data.get("roles", {}).keys())

    return roles


def get_role_details(role):
    catalog = load_career_catalog()

    for domain, domain_data in catalog["domains"].items():
        roles = domain_data.get("roles", {})

        if role in roles:
            return {
                "domain": domain,
                "role": role,
                **roles[role]
            }

    return None


def get_all_skills():
    catalog = load_career_catalog()
    skills = set()

    for domain_data in catalog["domains"].values():
        for role_data in domain_data.get("roles", {}).values():
            skills.update(role_data.get("skills", []))
            skills.update(role_data.get("optional_skills", []))

    return sorted(skills)

