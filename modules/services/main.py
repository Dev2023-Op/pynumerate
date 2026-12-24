import requests
import sys
from colours import RED, GREEN, YELLOW, BLUE, BOLD, RESET

r = ""
content = ""

try:
	target = sys.argv[1]
except IndexError:
	target = input(f"{BLUE}Whats the URL your testing? {RESET}")

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/152.0.0.0 Safari/537.36"
}

def wp():
    global content
    if "w.org" in content:
        print(f"{GREEN}[*] The target is likely WordPress{RESET}")

def drupal():
    global content
    if "(https://www.drupal.org)" in content:
        print(f"{GREEN}[*] The target is using Drupal{RESET}")

def yoast():
    global content
    if "This site is optimized with the Yoast SEO plugin" in content:
        print(f"{GREEN}[*] The target is using Yoast SEO{RESET}")

def shopify():
    global content
    if "https://cdn.shopify.com" in content:
        print(f"{GREEN}[*] The target is using Shopify{RESET}")

def wix():
    global content
    if "Wix.com Website Builder" in content:
        print(f"{GREEN}[*] The target is using Wix{RESET}")
    
def gtm():
    global content
    if "https://www.googletagmanager.com/gtm.js" in content or "<!-- Google Tag Manager -->" in content:
        print(f"{GREEN}[*] The target is using Google Tag Manager{RESET}")

def cloudflare():
    global r
    try:
        if r.headers["Server"] == "cloudflare":
            print(f"{GREEN}[*] The target is using Cloudflare{RESET}")
    except KeyError:
        pass

def handlebars():
    global content
    if "text/x-handlebars-template" in content or "https://cdn.jsdelivr.net/npm/handlebars@latest/dist/handlebars.js" in content:
        print(f"{GREEN}[*] The target is using handlebars{RESET}")

def apple_login():
    global content
    if "appleid-signin-client-id" in content:
        print(f"{GREEN}[*] The target is using sign in with apple{RESET}")

def jquery():
    global content
    if "jquery" in content:
        if "jquery.ui" in content:
            print(f"{GREEN}[*] The target is using jQuery and jQuery-UI{RESET}")

def sentry():
    global content
    if "sentry-trace" in content:
        print(f"{GREEN}[*] The target is using sentry{RESET}")

def unpkg():
    global content
    if "https://unpkg.com" in content:
        print(f"{GREEN}[*] The target is using unpkg{RESET}")

def anubis():
    global content
    if "Making sure you're not a bot!" in content:
        print(f"{GREEN}[*] The target is using anubis{RESET}")

def intercom():
    global content
    if '<div data-testid="launcher-default-open-icon" class="intercom' in content:
        print(f"{GREEN}[*] The target is using intercom{RESET}")

def lucide():
    global content
    if 'class="lucide' in content:
        print(f"{GREEN}[*] The target is using lucide{RESET}")

def tealium():
    global content
    if "tealium-" in content:
        print(f"{GREEN}[*] The target is using tealium{RESET}")

def main():
    global headers
    global target
    global r
    global content
    
    if "http://" not in target.lower() and "https://" not in target.lower():
        if input("HTTP or HTTPS?").lower() == "http":
            target = "http://" + target
        elif input("HTTP or HTTPS?").lower() == "https":
            target = "https://" + target
        else:
            print("invalid input")
            exit()

    try:
        r = requests.request("GET", target, headers=headers, timeout=0.5)
    except:
        print(f"{RED}[*] Target timed out{RESET}")
        exit()
    else:
        content = r.text

    try:
        print(f"{GREEN}[*] The target is powered by {r.headers['X-Powered-By']}")
    except KeyError:
        pass
            
    wp()
    drupal()
    yoast()
    shopify()
    wix()
    gtm()
    handlebars()
    apple_login()
    jquery()
    sentry()
    unpkg()
    anubis()
    intercom()
    lucide()
    tealium()
    
try:
	main()
except KeyboardInterrupt:
	print()
	print("exiting")

if __name__ == "__main__":
	try:
		main()
	except KeyboardInterrupt:
		print()
		print("exiting")
	exit()