import re
from playwright.sync_api import expect

# (re) is for regex(used to title check)

def test_google_search(page):
    page.wait_for_timeout(5000)
    page.goto("https://www.google.com")
    
    try:
        page.get_by_role("button",name="Accept all").click(timeout=6000)
    except:
        print("No Poop Up")
        

    page.get_by_role("combobox",name="Search").fill("playwright Python")        
    page.keyboard.press("Enter")
    
    expect(page).to_have_title(re.compile("Playwright",re.IGNORECASE))
    
    