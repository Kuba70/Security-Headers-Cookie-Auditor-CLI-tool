import requests
import argparse
import re
from playwright.sync_api import sync_playwright, Error as PlaywrightError


#######################OPTIONS###########################################
#||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
#Set the library
csp = ["Content-Security-Policy",
       "Strict-Transport-Security",
       "X-Frame-Options",
       "X-Content-Type-Options"]
#######################OPTIONS###########################################
#||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||


#Parsowanie argumentow
parser = argparse.ArgumentParser(description="COOKIES SEARCHER")
parser.add_argument("-w","--web", type=str, help="atack website format [https://example.org]")
args = parser.parse_args()
######

####Funkcja pomocnicza do akceptacji plikow cookies
def accept_cookies_if_present(page):
    # Wyrażenie regularne szukające najczęstszych fraz z przycisków
    cookie_regex = re.compile(
        r"(akceptuj|akceptuję|zgadzam się|zezwól|przejdź do serwisu|accept|accept all|allow all|agree)",
        re.IGNORECASE
    )

    # Szukamy widocznego przycisku z tym tekstem
    button = page.get_by_role("button", name=cookie_regex).or_(
        page.get_by_text(cookie_regex)
    ).first

    try:
        # Czekamy maksymalnie 2 sekundy – jeśli baner się pojawi, klikamy
        if button.is_visible(timeout=2000):
            button.click()
            print("[+] Wykryto i zaakceptowano banner cookies!")
    except Exception:
        # Jeśli nie ma baneru, kod po prostu leci dalej bez błędu
        pass

#### FUNKCJA DO ANALIZY NAGŁÓWKOW
def header_analyst():

    ########
    ##SPRAWDZ CZY ZMIENNA ISTNIEJE
    if not args.web:
        print("please start program at flags!!")
        return
    ## Wywolaj
    try:
        r = requests.get(args.web)
        if not r.status_code == 200:
            print(f"Website {args.web} dont requests")
            return
        header = r.headers
    except requests.exceptions.RequestException as e:
        print(f"Danger {e}")
        return
    if header == "":
        print("header is clear")
        return


#Filtracja po nie znalezionych nzagłówkach
    missing_csp = [h for h in csp if h.lower() not in[k.lower() for k in header.keys()]]
    print(f"Header is not set: {missing_csp}")

##########Sprawdzanie plikow cookies
def cookies_analyst():
    with sync_playwright() as p:
        if args.web == "":
            return
        try:
            browser = p.chromium.launch(headless=True)
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
                viewport={"width": 1920, "height": 1080}  # Udajemy normalny monitor Full HD
            )
            page = context.new_page()
            page.goto(args.web)
            page.wait_for_timeout(3000)

            try:
                accept_cookies_if_present(page)
                page.wait_for_timeout(3000)
            except Exception as e:
                print(f"{e}")
            cookies_playwright = context.cookies()
            browser.close()
        except PlaywrightError as e:
            print(f"Danger {e}")
            return
            cookies = ["Secure",
                       "HttpOnly",
                       "SameSite"]
        cookies_missing = []
        for c in cookies_playwright:
            name = c.get('name')
            is_secure = c.get('secure', False)
            is_httpOnly = c.get('httpOnly', False)
            samesite = c.get('sameSite', 'none')
            if not is_secure:
                cookies_missing.append("Secure")
            if not is_httpOnly:
                cookies_missing.append('httpOnly')
            if samesite in ['lax', 'none']:
                cookies_missing.append(f"SameSite ({samesite})")
        print(f"Flags cookies dont set: {cookies_missing}")



def main():
    header_analyst()
    cookies_analyst()
if __name__ == "__main__":
    main()