# 🚀 Multi-Source Job Portal Scraper

A modern web application that scrapes job listings from multiple job portals simultaneously, providing a beautiful and user-friendly interface.

## ✨ Features

- **Multi-Source Scraping**: Search across 4 major job portals
  - TimesJobs.com
  - Indeed.com
  - Glassdoor.com
  - Naukri.com
- **Beautiful Web Interface**: Modern, responsive design with smooth animations
- **Real-time Search**: Live job search with progress indicators
- **Advanced Filtering**: Filter jobs by source, location, and company
- **Excel Export**: Download results as Excel files with timestamps
- **Mobile Responsive**: Works perfectly on all devices
- **Error Handling**: Robust error handling and user feedback

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd "job portal"
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv job_portal_env
   ```

3. **Activate the virtual environment**
   ```bash
   # On macOS/Linux:
   source job_portal_env/bin/activate
   
   # On Windows:
   job_portal_env\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🚀 Usage

### Web Application (Recommended)

1. **Start the web server**
   ```bash
   python app.py
   ```

2. **Open your browser**
   Navigate to: `http://localhost:5000`

3. **Search for jobs**
   - Enter keywords (e.g., "python, django, java")
   - Select job sources
   - Click "Search Jobs"

4. **View and filter results**
   - Browse through job listings
   - Use filters to narrow down results
   - Download results as Excel file

### Command Line Interface

You can also use the original command-line interface:

```bash
python portal.py
```

## 📁 Project Structure

```
job portal/
├── app.py                 # Flask web application
├── portal.py             # Core scraping logic
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── templates/
│   └── index.html       # Main HTML template
└── static/
    ├── css/
    │   └── style.css    # Stylesheet
    └── js/
        └── script.js    # JavaScript functionality
```

## 🎨 Features in Detail

### Search Interface
- **Keyword Input**: Enter multiple keywords separated by commas
- **Source Selection**: Choose which job portals to search
- **Real-time Validation**: Form validation with helpful error messages

### Results Display
- **Job Cards**: Beautiful cards showing job details
- **Source Badges**: Color-coded badges for each job source
- **Quick Actions**: Direct links to job postings

### Filtering System
- **Source Filter**: Filter by specific job portals
- **Location Filter**: Search by location
- **Company Filter**: Filter by company name
- **Real-time Updates**: Filters apply instantly

### Export Features
- **Excel Download**: Download filtered results as Excel
- **Timestamped Files**: Automatic file naming with timestamps
- **Complete Data**: All job details included in export

## 🔧 Technical Details

### Backend
- **Flask**: Web framework for API endpoints
- **BeautifulSoup**: HTML parsing for web scraping
- **Pandas**: Data manipulation and Excel export
- **Requests**: HTTP requests for web scraping

### Frontend
- **HTML5**: Semantic markup
- **CSS3**: Modern styling with gradients and animations
- **JavaScript**: Dynamic functionality and API calls
- **Font Awesome**: Icons for better UX

### Scraping Features
- **Rate Limiting**: Prevents being blocked by websites
- **Error Handling**: Graceful handling of scraping errors
- **User Agents**: Proper headers for web requests
- **Timeout Management**: Prevents hanging requests

## 🌐 Supported Job Portals

| Portal | URL | Features |
|--------|-----|----------|
| TimesJobs | timesjobs.com | Indian job market focus |
| Indeed | indeed.com | Global job listings |
| Glassdoor | glassdoor.com | Company reviews + jobs |
| Naukri | naukri.com | Indian job portal |

## ⚠️ Important Notes

### Legal Considerations
- This tool is for educational and personal use
- Respect robots.txt files and website terms of service
- Use responsibly and don't overload servers
- Consider implementing delays between requests

### Rate Limiting
The application includes built-in delays to prevent overwhelming job portals:
- 1-3 seconds between requests
- Random delays to appear more human-like
- Proper user agent headers

### Error Handling
- Graceful handling of network errors
- Fallback mechanisms for failed requests
- User-friendly error messages
- Detailed logging for debugging

## 🐛 Troubleshooting

### Common Issues

1. **Installation Errors**
   ```bash
   # Try upgrading pip first
   pip install --upgrade pip
   
   # Install dependencies one by one if needed
   pip install beautifulsoup4 requests pandas openpyxl lxml flask
   ```

2. **Port Already in Use**
   ```bash
   # Change port in app.py
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

3. **Scraping Not Working**
   - Check internet connection
   - Verify website structure hasn't changed
   - Try with different keywords
   - Check console for error messages

### Debug Mode
Run the application in debug mode for detailed error messages:
```bash
python app.py
```

## 🤝 Contributing

Feel free to contribute to this project:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

This project is for educational purposes. Please respect the terms of service of the websites being scraped.

## 🙏 Acknowledgments

- BeautifulSoup for HTML parsing
- Flask for the web framework
- Font Awesome for icons
- All job portals for providing job data

---

**Happy Job Hunting! 🎯**
