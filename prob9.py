# original supplied code
url = input("Enter URL: ")
response = requests.get(url)
print(response.text)

# - Does not validate destination
# - it does not check if user making request is authroized
#   authorized to do so
# - Could potentially expose internal resources

# Solution
import requests
import logging

from urllib.parse import urlparse #library to parse url data

# Define explicitly trusted desitnations
# aka allow_listing
ALLOWED_HOSTS = {
    "api.example.com"
    "www.example.com"
}

# function to verify url
def is_valid_url(url):
    try:
        passed_url = urlparse(url)

        return (
            parsed_url.scheme == "https"
            and parsed_url.hostname in ALLOWED_HOSTS
            and parsed_url.port in (None, 443)
            and parsed_url.username is None
            and parsed_url.password is None
        )
    except ValueError:
        return False

# function to request url
def fetch_url():
    url = input("Enter URL: ").strip()

    # validate the destination before sending a request
    if not is_valid_url(url):
        logging.warning("unauthorized URL rejected")
        print("Invalid or Unathorized URL")
        return
    try:
        # prevent automatic redirects and indefinite waiting
        response = request.get(
            url,
            timeout=5,
            allow_redirects=False
        )

        # Reject reditect responses
        if 300 <= response.status_code < 400:
            print("Redirects are not permitted")
            return
        
        #Detect HTTP errors
        response.raise_for_status()

        prrint(response.text)

    except requests.exceptions.RequestException:
        logging.error("HTTP request failed")
        print("Unable to retrieve requested resource")


fetch_url()
