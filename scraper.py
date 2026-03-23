from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import pandas as pd
import time

def setup_driver():
    chrome_options = Options()
    # Keeping it visible for now so you can watch it work!
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_argument("window-size=1280,800")
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=chrome_options)

def get_job_links(driver, search_url):
    print(f"Step 1: Fetching search results from {search_url}...")
    driver.get(search_url)
    time.sleep(5)  # Let the page load
    
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    job_links = []
    
    # LinkedIn logged-out view usually puts the URL in an <a> tag with this class.
    # Note: If it returns 0, you'll need to Inspect Element on the job link!
    link_elements = soup.find_all('a', class_='base-card__full-link')
    
    for link in link_elements:
        href = link.get('href')
        if href:
            # Clean up the URL by stripping tracking parameters after the '?'
            clean_url = href.split('?')[0]
            job_links.append(clean_url)
            
    # Let's just return the first 5 links for our MVP so we don't get blocked
    return job_links[:5] 

def get_full_description(driver, job_url):
    print(f"Step 2: Fetching full description for {job_url}...")
    driver.get(job_url)
    time.sleep(3)  # Let the individual job page load
    
    soup = BeautifulSoup(driver.page_source, 'html.parser')
    
    # Grab the job title
    title_element = soup.find('h1', class_='top-card-layout__title')
    title = title_element.text.strip() if title_element else "Unknown Title"
    
    # Grab the full description
    # LinkedIn logged-out view usually uses this class for the description body
    desc_element = soup.find('div', class_='show-more-less-html__markup')
    description = desc_element.text.strip() if desc_element else "No description found"
    
    return {
        'title': title,
        'url': job_url,
        'description': description
    }

if __name__ == "__main__":
    target_search_url = "https://www.linkedin.com/jobs/search?keywords=MLOps&location=United%20States"
    driver = setup_driver()
    
    try:
        # Step 1: Collect URLs
        links = get_job_links(driver, target_search_url)
        print(f"Found {len(links)} job links to process.")
        
        # Step 2: Visit each URL and scrape the full details
        jobs_data = []
        for link in links:
            job_details = get_full_description(driver, link)
            jobs_data.append(job_details)
            # Be polite to the server: wait 2 seconds before hitting the next page
            time.sleep(2) 
            
        # Step 3: Save to CSV
        df = pd.DataFrame(jobs_data)
        df.to_csv("scraped_full_jobs.csv", index=False)
        print("\nSuccess! Full job descriptions saved to scraped_full_jobs.csv")
        
    finally:
        driver.quit()