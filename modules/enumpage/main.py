import sys
import requests
from colours import RED, GREEN, YELLOW, BLUE, BOLD, RESET

try:
	target = sys.argv[1]
except IndexError:
	target = input(f"{BLUE}Whats the URL your testing? {RESET}")
try:
	try:
		with open("modules/enumpage/common.txt", "r") as file:
			wordlist = file.read().splitlines()
	except FileNotFoundError:
		try:
			with open("common.txt", "r") as file:
				wordlist = file.read().splitlines()
		except FileNotFoundError:
			print(f"{YELLOW}[*] wordlist not found{RESET}")
	headers = {
		"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36"
	}
	for item in wordlist:
		try:
			r = requests.request(method="GET", url="https://" + target + "/" + item, headers=headers, timeout=0.5)
		except requests.exceptions.RequestException:
			try:
				r = requests.request(method="GET", url="http://" + target + "/" + item, headers=headers, timeout=0.5)
			except requests.exceptions.RequestException:
				pass
		try:
	
			if r != "":
				if "error" not in r.text.lower() and "went wrong" not in r.text.lower() and "forbidden" not in r.text.lower():
					print(f"{GREEN}[*] Page Found: {target}/{item}")
		except (UnboundLocalError,NameError):
			pass
		r = ""

except KeyboardInterrupt:
	print()
	print(f"{RESET}exiting")
