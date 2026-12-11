"""Constants for Jablotron API integration."""

API_VERSION = "2.2"
API_URL = f"https://api.jablonet.net/api/{API_VERSION}"
GRAPHQL_URL = "https://graph.jablotron.cloud/graphql"
# Seconds to wait for a response before giving up, so a hanging connection cannot block forever.
DEFAULT_REQUEST_TIMEOUT = 30
# The GraphQL API rejects event pages larger than roughly 20-24 with a generic validation error.
GRAPHQL_MAX_PAGE_SIZE = 20
# Identify the client as the MyJABLOTRON app. White-label apps of Jablotron partners use the same API with
# their own vendor id and client version, and their accounts can only log in with those values.
DEFAULT_VENDOR_ID = "JABLOTRON:Jablotron"
DEFAULT_CLIENT_VERSION = "MYJ-PUB-ANDROID-15"
HEADERS = {
    "x-vendor-id": DEFAULT_VENDOR_ID,
    "x-client-version": DEFAULT_CLIENT_VERSION,
    "accept-encoding": "*",
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Accept-Language": "en",
}
