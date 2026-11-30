DOMAIN = "atvnotif"

CONF_IP_ADDRESS = "ip_address"
CONF_PORT = "port"
CONF_PAIRING_CODE = "pairing_code"

DEFAULT_PORT = 7878

# Options (set via OptionsFlow after initial setup)
CONF_ENABLE_APP_LAUNCHER = "enable_app_launcher"
CONF_ENABLE_NOTIFY_ENTITY = "enable_notify_entity"


def normalize_pairing_code(code):
    """Return the pairing UUID in one canonical form, or None if empty."""
    code = (code or "").strip().lower()
    return code or None
