# API is a set of functions and procedures that allow the creation of applications which access the features or data of an operating system, application, or other service.

import requests


url = "https://api.frankfurter.dev/v2/rate/USD/INR"
response = requests.get(url)

print(response.json())
print(response.status_code)


try:
    response2 = requests.get("https://api.frankfurter.dev/v2/rates")

    response2.raise_for_status()  # Raise an exception for HTTP errors
    print(response2.json())
except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error occurred: {http_err}")


