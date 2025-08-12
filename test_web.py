from portal_debug import JobPortalScraperDebug
import json

def test_web_integration():
    """Test the scraper integration for the web app"""
    scraper = JobPortalScraperDebug()
    
    # Test with sample keywords
    keywords = ['python', 'developer']
    sources = ['timesjobs', 'indeed', 'glassdoor', 'naukri']
    
    print("Testing web integration...")
    print(f"Keywords: {keywords}")
    print(f"Sources: {sources}")
    
    # Test individual sources
    all_jobs = []
    
    source_mapping = {
        'timesjobs': scraper.scrape_timesjobs,
        'indeed': scraper.scrape_indeed,
        'glassdoor': scraper.scrape_glassdoor,
        'naukri': scraper.scrape_naukri
    }
    
    for source in sources:
        if source in source_mapping:
            try:
                jobs = source_mapping[source](keywords)
                all_jobs.extend(jobs)
                print(f"✅ {source}: {len(jobs)} jobs")
            except Exception as e:
                print(f"❌ {source}: Error - {e}")
    
    print(f"\nTotal jobs found: {len(all_jobs)}")
    
    # Test JSON serialization (for web API)
    try:
        json_data = json.dumps(all_jobs, indent=2)
        print("✅ JSON serialization successful")
        print(f"JSON size: {len(json_data)} characters")
    except Exception as e:
        print(f"❌ JSON serialization failed: {e}")
    
    # Show sample job structure
    if all_jobs:
        print("\nSample job structure:")
        sample_job = all_jobs[0]
        for key, value in sample_job.items():
            print(f"  {key}: {value}")
    
    return all_jobs

if __name__ == '__main__':
    jobs = test_web_integration()
    print(f"\nTest completed with {len(jobs)} jobs")
