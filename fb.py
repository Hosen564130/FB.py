#!/usr/bin/env python3
"""
📚 FACEBOOK CHECKER - 10 WORKERS (CHROME)
GitHub Codespaces Optimized
"""

import time
import os
import random
import threading
import gc
import json
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

# ==================== CONFIG ====================

FOLDER = "/workspaces/fb-checker"
os.makedirs(FOLDER, exist_ok=True)
os.makedirs(f"{FOLDER}/screenshots", exist_ok=True)

NUMBERS_FILE = f"{FOLDER}/numbers.txt"
RESULTS_FILE = f"{FOLDER}/results.txt"
FOUND_FILE = f"{FOLDER}/found.txt"
ERROR_FILE = f"{FOLDER}/errors.txt"

MAX_WORKERS = 10
STEP5_MIN = 10
STEP5_MAX = 15
OTHER_MIN = 1.5
OTHER_MAX = 3
HEADLESS = True
PAGE_LOAD_TIMEOUT = 20

# ==================== 50+ USER-AGENTS ====================

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/111.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/109.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/107.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/106.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/120.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/119.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/118.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/117.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/118.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:109.0) Gecko/20100101 Firefox/120.0",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Safari/605.1.15",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/120.0",
    "Mozilla/5.0 (Linux; Android 10; SM-G973F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (Linux; Android 11; SM-G998B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (Linux; Android 12; SM-S908B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.1 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (iPad; CPU OS 17_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2 Mobile/15E148 Safari/604.1",
]

# ==================== LOCK ====================

lock = threading.Lock()
ua_counter = 0
found_numbers = []
not_found_numbers = []
error_numbers = []
rate_limited_numbers = []
sms_sent_numbers = []

# ==================== FUNCTIONS ====================

def create_driver(worker_id):
    """Chrome Driver তৈরি করুন"""
    global ua_counter
    
    options = Options()
    if HEADLESS:
        options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--disable-images')
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    options.binary_location = "/usr/bin/chromium-browser"
    
    # User-Agent
    with lock:
        ua_counter += 1
        ua_index = ua_counter % len(USER_AGENTS)
    user_agent = USER_AGENTS[ua_index]
    options.add_argument(f'--user-agent={user_agent}')
    
    service = Service('/usr/bin/chromedriver')
    driver = webdriver.Chrome(service=service, options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver, user_agent

def click_by_text(driver, actions, text):
    """টেক্সট দিয়ে ক্লিক"""
    try:
        element = driver.find_element(By.XPATH, f"//*[contains(text(), '{text}')]")
        if element.is_displayed():
            actions.move_to_element(element).click().perform()
            return True
    except:
        pass
    return False

def worker(worker_id, numbers):
    """প্রতিটি ওয়ার্কার"""
    time.sleep(worker_id * 0.3)
    
    for idx, number in enumerate(numbers):
        driver = None
        try:
            print(f"\n🔹 Worker {worker_id+1}: [{idx+1}] {number}")
            
            driver, user_agent = create_driver(worker_id)
            driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)
            actions = ActionChains(driver)
            
            # Forgot Password Page
            driver.get("https://www.facebook.com/login/identify/")
            time.sleep(random.uniform(OTHER_MIN, OTHER_MAX))
            
            # Cookies
            click_by_text(driver, actions, "Allow all cookies")
            time.sleep(0.5)
            
            # Type Number
            try:
                email_input = driver.find_element(By.ID, "email")
                email_input.clear()
                email_input.send_keys(number)
                print(f"   ✅ Typed: {number}")
            except:
                print(f"   ❌ Input not found")
                driver.quit()
                continue
            
            # Click Continue
            try:
                continue_btn = driver.find_element(By.ID, "did_submit")
                continue_btn.click()
                print(f"   ✅ Clicked Continue")
            except:
                print(f"   ❌ Continue not found")
                driver.quit()
                continue
            
            time.sleep(random.uniform(STEP5_MIN, STEP5_MAX))
            
            # Check Result
            html = driver.page_source
            
            # Screenshot
            try:
                driver.save_screenshot(f"{FOLDER}/screenshots/{number}_w{worker_id+1}.png")
            except:
                pass
            
            if "Password" in html and "Log in" in html:
                print(f"   ✅ ACCOUNT FOUND: {number}")
                with lock:
                    if number not in found_numbers:
                        found_numbers.append(number)
                
                # Try SMS
                try:
                    if click_by_text(driver, actions, "Try another way"):
                        time.sleep(1)
                        if click_by_text(driver, actions, "SMS"):
                            time.sleep(1)
                            if click_by_text(driver, actions, "Continue"):
                                print(f"   ✅ SMS SENT!")
                                with lock:
                                    sms_sent_numbers.append(number)
                except:
                    pass
            
            elif "couldn't find" in html.lower():
                print(f"   ❌ NOT FOUND: {number}")
                with lock:
                    not_found_numbers.append(number)
            
            elif "too many" in html.lower():
                print(f"   ⚠️ RATE LIMITED: {number}")
                with lock:
                    rate_limited_numbers.append(number)
            
            else:
                print(f"   ❓ UNKNOWN: {number}")
                with lock:
                    error_numbers.append(number)
            
            driver.quit()
            
            if idx % 10 == 0:
                gc.collect()
            
        except Exception as e:
            print(f"   ❌ Error: {str(e)[:50]}")
            with lock:
                error_numbers.append(number)
            if driver:
                driver.quit()

# ==================== MAIN ====================

def main():
    print("\n" + "="*60)
    print("📚 FACEBOOK CHECKER - 10 WORKERS (CHROME)")
    print("="*60)
    print(f"🔹 Workers: {MAX_WORKERS}")
    print(f"🔄 User-Agents: {len(USER_AGENTS)}")
    print(f"🔇 Headless: {HEADLESS}")
    print("="*60)
    
    if not os.path.exists(NUMBERS_FILE):
        with open(NUMBERS_FILE, 'w') as f:
            f.write("+2250778250275\n+21624830393\n")
        print(f"✅ Sample file created: {NUMBERS_FILE}")
        return
    
    with open(NUMBERS_FILE, 'r') as f:
        numbers = [line.strip() for line in f if line.strip() and not line.startswith('#')]
    
    if not numbers:
        print("❌ No numbers found!")
        return
    
    print(f"📊 Total: {len(numbers)} numbers")
    
    chunk_size = (len(numbers) + MAX_WORKERS - 1) // MAX_WORKERS
    chunks = [numbers[i:i+chunk_size] for i in range(0, len(numbers), chunk_size)]
    
    confirm = input("\nContinue? (y/n): ").strip().lower()
    if confirm != 'y':
        return
    
    threads = []
    start_time = time.time()
    
    try:
        for i, chunk in enumerate(chunks):
            if chunk:
                t = threading.Thread(target=worker, args=(i, chunk))
                t.start()
                threads.append(t)
                time.sleep(0.5)
        
        for t in threads:
            t.join()
        
        elapsed = time.time() - start_time
        
        print("\n" + "="*60)
        print("📊 FINAL SUMMARY")
        print("="*60)
        print(f"✅ Found: {len(found_numbers)}")
        print(f"📱 SMS Sent: {len(sms_sent_numbers)}")
        print(f"❌ Not Found: {len(not_found_numbers)}")
        print(f"⚠️ Rate Limited: {len(rate_limited_numbers)}")
        print(f"❌ Errors: {len(error_numbers)}")
        print(f"⏱️ Time: {elapsed/60:.1f} minutes")
        
        with open(FOUND_FILE, 'w') as f:
            for num in found_numbers:
                f.write(f"{num}\n")
        
        with open(RESULTS_FILE, 'w') as f:
            f.write("="*60 + "\n")
            f.write("📊 RESULTS\n")
            f.write("="*60 + "\n")
            f.write(f"Found: {len(found_numbers)}\n")
            for num in found_numbers:
                f.write(f"  ✅ {num}\n")
        
        print(f"\n💾 Results saved!")
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Stopped by user")

if __name__ == "__main__":
    main()