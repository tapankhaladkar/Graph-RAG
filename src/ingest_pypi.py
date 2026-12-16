import requests

def fetch_pypi(package):
    response = requests.get(f"https://pypi.org/pypi/{package}/json", timeout=10)
    response.raise_for_status()
    return response.json()

def add_pypi_facts(store, package):
    info = fetch_pypi(package)["info"]
    store.add_quad(package, "latest_version", info["version"], "pypi")
    store.add_quad(package, "requires_python", info.get("requires_python") or "unknown", "pypi")
    return store