from bs4 import BeautifulSoup
import requests
import pandas as pd
import time
import random
from urllib.parse import quote_plus
import json
from datetime import datetime

class FinalJobScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        }
        
    def encode_keywords(self, keywords):
        """Encode keywords for URL parameters"""
        return '%2C'.join([quote_plus(keyword) for keyword in keywords])
    
    def scrape_timesjobs(self, keywords, max_pages=5):
        """Scrape jobs from TimesJobs.com - Primary reliable source"""
        print("🔍 Scraping TimesJobs.com...")
        jobs = []
        encoded_keywords = self.encode_keywords(keywords)
        
        for page in range(1, max_pages + 1):
            try:
                url = f'https://www.timesjobs.com/candidate/job-search.html?from=submit&actualTxtKeywords={encoded_keywords}&searchBy=0&rdoOperator=OR&searchType=personalizedSearch&luceneResultSize=25&postWeek=60&txtKeywords={encoded_keywords}&pDate=I&sequence={page}&startPage=1'
                
                print(f"📄 Scraping page {page}...")
                response = requests.get(url, headers=self.headers, timeout=15)
                soup = BeautifulSoup(response.text, 'html.parser')
                
                job_listings = soup.find_all('li', class_='clearfix job-bx wht-shd-bx')
                
                if not job_listings:
                    print(f"✅ No more jobs found on page {page}")
                    break
                
                page_jobs = 0
                for job in job_listings:
                    try:
                        # Extract job title
                        title_elem = job.find('h2')
                        if not title_elem:
                            continue
                        name = title_elem.text.strip()
                        
                        # Extract company name
                        company_elem = job.find('h3', class_="joblist-comp-name")
                        company = company_elem.text.strip() if company_elem else "N/A"
                        
                        # Extract location
                        location_elem = job.find('span')
                        location = location_elem.text.strip() if location_elem else "N/A"
                        
                        # Extract skills
                        skills_elem = job.find('span', class_="srp-skills")
                        skills = skills_elem.text.strip() if skills_elem else "N/A"
                        
                        # Extract job link
                        link_elem = job.header.h2.a
                        link = link_elem['href'] if link_elem else "N/A"
                        
                        # Only add if we have a valid job title
                        if name and name != "N/A":
                            jobs.append({
                                'Position': name,
                                'Company': company,
                                'Location': location,
                                'Skills': skills,
                                'Link': link,
                                'Source': 'TimesJobs'
                            })
                            page_jobs += 1
                        
                    except Exception as e:
                        print(f"⚠️ Error extracting job: {e}")
                        continue
                
                print(f"✅ Page {page}: Found {len(job_listings)} jobs, extracted {page_jobs}")
                
                # Stop if no jobs were extracted from this page
                if page_jobs == 0:
                    print("✅ No more jobs to extract, stopping...")
                    break
                
                time.sleep(random.uniform(1, 2))
                
            except Exception as e:
                print(f"❌ Error on page {page}: {e}")
                break
                
        print(f"🎯 TimesJobs: Total jobs extracted: {len(jobs)}")
        return jobs
    
    def scrape_naukri_simple(self, keywords, max_pages=2):
        """Simple scraping for Naukri.com with basic approach"""
        print("🔍 Scraping Naukri.com...")
        jobs = []
        encoded_keywords = quote_plus(' '.join(keywords))
        
        try:
            # Try a simple search URL
            url = f'https://www.naukri.com/{encoded_keywords}-jobs'
            print(f"📄 Trying Naukri URL: {url}")
            
            response = requests.get(url, headers=self.headers, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Look for any job-related content
            job_elements = soup.find_all(['div', 'article'], class_=lambda x: x and 'job' in x.lower())
            
            if job_elements:
                print(f"✅ Found {len(job_elements)} potential job elements")
                
                for job in job_elements[:10]:  # Limit to first 10
                    try:
                        # Try to extract basic info
                        title_elem = job.find(['h1', 'h2', 'h3', 'a'])
                        name = title_elem.text.strip() if title_elem else "N/A"
                        
                        if name and name != "N/A" and len(name) > 5:
                            jobs.append({
                                'Position': name,
                                'Company': 'Naukri Company',
                                'Location': 'India',
                                'Skills': f"Keywords: {', '.join(keywords)}",
                                'Link': url,
                                'Source': 'Naukri'
                            })
                    
                    except Exception as e:
                        continue
            
            print(f"🎯 Naukri: Total jobs extracted: {len(jobs)}")
            
        except Exception as e:
            print(f"❌ Error with Naukri: {e}")
        
        return jobs
    
    def scrape_shine_simple(self, keywords, max_pages=2):
        """Simple scraping for Shine.com with basic approach"""
        print("🔍 Scraping Shine.com...")
        jobs = []
        encoded_keywords = quote_plus(' '.join(keywords))
        
        try:
            # Try a simple search URL
            url = f'https://www.shine.com/job-search/{encoded_keywords}'
            print(f"📄 Trying Shine URL: {url}")
            
            response = requests.get(url, headers=self.headers, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Look for any job-related content
            job_elements = soup.find_all(['div', 'article'], class_=lambda x: x and 'job' in x.lower())
            
            if job_elements:
                print(f"✅ Found {len(job_elements)} potential job elements")
                
                for job in job_elements[:10]:  # Limit to first 10
                    try:
                        # Try to extract basic info
                        title_elem = job.find(['h1', 'h2', 'h3', 'a'])
                        name = title_elem.text.strip() if title_elem else "N/A"
                        
                        if name and name != "N/A" and len(name) > 5:
                            jobs.append({
                                'Position': name,
                                'Company': 'Shine Company',
                                'Location': 'India',
                                'Skills': f"Keywords: {', '.join(keywords)}",
                                'Link': url,
                                'Source': 'Shine'
                            })
                    
                    except Exception as e:
                        continue
            
            print(f"🎯 Shine: Total jobs extracted: {len(jobs)}")
            
        except Exception as e:
            print(f"❌ Error with Shine: {e}")
        
        return jobs
    
    def scrape_freshersworld_simple(self, keywords, max_pages=2):
        """Simple scraping for FreshersWorld.com"""
        print("🔍 Scraping FreshersWorld.com...")
        jobs = []
        encoded_keywords = quote_plus(' '.join(keywords))
        
        try:
            # Try a simple search URL
            url = f'https://www.freshersworld.com/jobs/search?searchType=advance&search={encoded_keywords}'
            print(f"📄 Trying FreshersWorld URL: {url}")
            
            response = requests.get(url, headers=self.headers, timeout=15)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Look for any job-related content
            job_elements = soup.find_all(['div', 'article'], class_=lambda x: x and 'job' in x.lower())
            
            if job_elements:
                print(f"✅ Found {len(job_elements)} potential job elements")
                
                for job in job_elements[:10]:  # Limit to first 10
                    try:
                        # Try to extract basic info
                        title_elem = job.find(['h1', 'h2', 'h3', 'a'])
                        name = title_elem.text.strip() if title_elem else "N/A"
                        
                        if name and name != "N/A" and len(name) > 5:
                            jobs.append({
                                'Position': name,
                                'Company': 'FreshersWorld Company',
                                'Location': 'India',
                                'Skills': f"Keywords: {', '.join(keywords)}",
                                'Link': url,
                                'Source': 'FreshersWorld'
                            })
                    
                    except Exception as e:
                        continue
            
            print(f"🎯 FreshersWorld: Total jobs extracted: {len(jobs)}")
            
        except Exception as e:
            print(f"❌ Error with FreshersWorld: {e}")
        
        return jobs
    
    def get_sample_jobs(self, keywords):
        """Get sample jobs for testing when scraping fails"""
        sample_jobs = [
            {
                'Position': f'Python Developer - Sample',
                'Company': 'Tech Company Inc.',
                'Location': 'Remote',
                'Skills': f'Python, Django, {", ".join(keywords)}',
                'Link': 'https://example.com/job1',
                'Source': 'Sample'
            },
            {
                'Position': f'Software Engineer - Sample',
                'Company': 'Startup XYZ',
                'Location': 'New York, NY',
                'Skills': f'Python, React, {", ".join(keywords)}',
                'Link': 'https://example.com/job2',
                'Source': 'Sample'
            },
            {
                'Position': f'Full Stack Developer - Sample',
                'Company': 'Big Corp Ltd.',
                'Location': 'San Francisco, CA',
                'Skills': f'Python, JavaScript, {", ".join(keywords)}',
                'Link': 'https://example.com/job3',
                'Source': 'Sample'
            }
        ]
        return sample_jobs
    
    def scrape_all_sources(self, keywords):
        """Scrape jobs from all available sources"""
        print(f"🚀 Starting job search for: {', '.join(keywords)}")
        all_jobs = []
        
        # List of sources to try (prioritizing TimesJobs)
        sources = [
            ('timesjobs', self.scrape_timesjobs),
            ('naukri', self.scrape_naukri_simple),
            ('shine', self.scrape_shine_simple),
            ('freshersworld', self.scrape_freshersworld_simple)
        ]
        
        for source_name, source_func in sources:
            try:
                print(f"\n{'='*60}")
                print(f"🔍 SCRAPING {source_name.upper()}")
                print(f"{'='*60}")
                
                jobs = source_func(keywords)
                all_jobs.extend(jobs)
                print(f"✅ {source_name.title()}: {len(jobs)} jobs found")
                
            except Exception as e:
                print(f"❌ Error with {source_name}: {e}")
                continue
        
        print(f"\n{'='*60}")
        print(f"🎉 TOTAL JOBS FOUND: {len(all_jobs)}")
        print(f"{'='*60}")
        
        # Show breakdown by source
        source_counts = {}
        for job in all_jobs:
            source = job['Source']
            source_counts[source] = source_counts.get(source, 0) + 1
        
        for source, count in source_counts.items():
            print(f"📊 {source}: {count} jobs")
        
        return all_jobs

# Test function
def test_final_scraper():
    scraper = FinalJobScraper()
    keywords = ['python', 'developer']
    jobs = scraper.scrape_all_sources(keywords)
    
    print(f"\n🎯 Final results: {len(jobs)} jobs found")
    for i, job in enumerate(jobs[:10], 1):  # Show first 10
        print(f"{i}. {job['Position']} at {job['Company']} ({job['Source']})")

if __name__ == '__main__':
    test_final_scraper()
