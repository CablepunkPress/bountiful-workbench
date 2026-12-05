"""The workbench's settings.

An agent's config.toml overrides any of these by giving the same name in any case.
Read them as config.NAME after importing the module, so overrides are seen.
"""

WORKBENCH_OPEN = False


def apply_overrides(overrides: dict) -> None:
    """Apply the agent's config.toml to these settings."""
    settings = globals()
    for key, value in overrides.items():
        name = key.upper()
        if name in settings:
            settings[name] = value
