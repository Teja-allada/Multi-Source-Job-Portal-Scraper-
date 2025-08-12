from flask import Flask, render_template, request, jsonify, send_file
from portal_final import FinalJobScraper as JobPortalScraper
import pandas as pd
import io
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'

# Initialize the scraper
scraper = JobPortalScraper()

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search_jobs():
    """API endpoint to search for jobs"""
    try:
        data = request.get_json()
        keywords = data.get('keywords', '').strip()
        sources = data.get('sources', [])
        
        if not keywords:
            return jsonify({'success': False, 'error': 'Keywords are required'})
        
        if not sources:
            return jsonify({'success': False, 'error': 'At least one source must be selected'})
        
        # Parse keywords
        keyword_list = [k.strip() for k in keywords.split(',') if k.strip()]
        
        # Map frontend source names to scraper methods
        source_mapping = {
            'timesjobs': scraper.scrape_timesjobs,
            'naukri': scraper.scrape_naukri_simple,
            'shine': scraper.scrape_shine_simple,
            'freshersworld': scraper.scrape_freshersworld_simple
        }
        
        all_jobs = []
        
        # Scrape from selected sources
        for source in sources:
            if source in source_mapping:
                try:
                    jobs = source_mapping[source](keyword_list)
                    all_jobs.extend(jobs)
                    print(f"Scraped {len(jobs)} jobs from {source}")
                except Exception as e:
                    print(f"Error scraping from {source}: {e}")
                    continue
        
        return jsonify({
            'success': True,
            'jobs': all_jobs,
            'total': len(all_jobs)
        })
        
    except Exception as e:
        print(f"Search error: {e}")
        return jsonify({'success': False, 'error': 'An error occurred while searching for jobs'})

@app.route('/download', methods=['POST'])
def download_excel():
    """API endpoint to download jobs as Excel file"""
    try:
        data = request.get_json()
        jobs = data.get('jobs', [])
        
        if not jobs:
            return jsonify({'success': False, 'error': 'No jobs to download'})
        
        # Create DataFrame
        df = pd.DataFrame(jobs)
        
        # Create Excel file in memory
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Jobs', index=False)
        
        output.seek(0)
        
        # Generate filename with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f'jobs_{timestamp}.xlsx'
        
        return send_file(
            output,
            mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            as_attachment=True,
            download_name=filename
        )
        
    except Exception as e:
        print(f"Download error: {e}")
        return jsonify({'success': False, 'error': 'An error occurred while creating the Excel file'})

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static/css', exist_ok=True)
    os.makedirs('static/js', exist_ok=True)
    
    print("🚀 Starting Job Portal Scraper Web Application...")
    print("📱 Open your browser and go to: http://localhost:5001")
    print("🔍 The application will scrape jobs from multiple sources")
    print("💾 Results can be downloaded as Excel files")
    
    app.run(debug=True, host='0.0.0.0', port=5001)
