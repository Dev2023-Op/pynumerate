import requests
import sys
import subprocess
from colours import RED, GREEN, YELLOW, BLUE, BOLD, RESET
from errors import *

subdoms = []
dirs = []
buckets = []
try:
	target = sys.argv[1]
except IndexError:
	target = input(f"{BLUE}Whats the URL your testing? {RESET}")
	#exit()

def subdomains():
	global subdoms
	global target
	try:
		with open("modules/basic/subdomains.txt", "r") as file:
			wordlist = file.read().splitlines()
	except FileNotFoundError:
		try:
			with open("subdomains.txt", "r") as file:
				wordlist = file.read().splitlines()
		except FileNotFoundError:
			print(f"{YELLOW}[*] subdomains wordlist not found{RESET}")
	subdoms.append(target)
	headers = {
		"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36"
	}
	for item in wordlist:
		try:
			r = requests.request(method="GET", url="https://" + item + "." + target, headers=headers, timeout=0.5)
		except requests.exceptions.RequestException:
			try:
				r = requests.request(method="GET", url="http://" + item + "." + target, headers=headers, timeout=0.5)
			except requests.exceptions.RequestException:
				pass
		try:
			
			if r != "":
				if "404" not in r:
					print(f"[*] Subdomain Found: {item}.{target}")
					subdoms.append(f"{item}.{target}")
		except UnboundLocalError as e:
			pass
		r = ""
		
def directorys():
	global dirs
	global target
	with open("common.txt", "r") as file:
		wordlist = file.read().splitlines()
	headers = {
		"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36"
	}
	for item in wordlist:
		try:
			r = requests.request(method="GET", url="https://" + target + "/" + item, headers=headers, timeout=0.5)
		except requests.exceptions.RequestException:
			pass
		try:
			
			if r != "":
				if "200" in r:
					print(f"[*] Directory Found: https://{target}/{item}")
					dirs.append(f"{target}/{item}")
		except UnboundLocalError as e:
			pass
		r = ""
		
def s3():
	global subdoms
	try:
		result = str(subprocess.run("aws", capture_output=True, text=True, shell=False))
	except FileNotFoundError:
		raise DependencyError
		pass
	if result.returncode == 0:
		for item in subdoms:
			cmd = "aws s3 ls s3://" + item + " --no-sign-request"
			result = subprocess.run(cmd, capture_output=True, text=True, shell=False)
			if "ERROR" not in result.stdout and "ERROR" not in result.stderr:
				print(f"[*] S3 bucket found: s3://{item}")

if target.startswith("https://"):
	clean_url = url.removeprefix("https://")
elif target.startswith("http://"):
	clean_url = url.removeprefix("http://")
try:
	subdomains()
	try:
		s3()
	except DependencyError:
		print(f"{RED}[*] Error: AWS cli does not seem to be installed globaly {RESET}")
except KeyboardInterrupt:
	print()
	print("exiting")

if __name__ == "__main__":
	try:
		subdomains()
		s3()
	except KeyboardInterrupt:
		print()
		print("exiting")
	exit()
