import yaml

FIELDS = ["status", "replacement", "since_version"]

def add_curated_facts(store, path="data/curated/api_status.yaml"):
    with open(path) as f:
        entries = yaml.safe_load(f)
    for entry in entries:
        for field in FIELDS:
            if field in entry:
                store.add_quad(entry["subject"], field, str(entry[field]), "curated")
    return store