// Global variables
let currentJobs = [];
let filteredJobs = [];

// DOM elements
const searchForm = document.getElementById('searchForm');
const loadingSection = document.getElementById('loadingSection');
const resultsSection = document.getElementById('resultsSection');
const errorSection = document.getElementById('errorSection');
const jobsList = document.getElementById('jobsList');
const totalJobsSpan = document.getElementById('totalJobs');
const downloadBtn = document.getElementById('downloadBtn');
const clearBtn = document.getElementById('clearBtn');
const sourceFilter = document.getElementById('sourceFilter');
const locationFilter = document.getElementById('locationFilter');
const companyFilter = document.getElementById('companyFilter');

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    searchForm.addEventListener('submit', handleSearch);
    downloadBtn.addEventListener('click', downloadExcel);
    clearBtn.addEventListener('click', clearResults);
    
    // Filter event listeners
    sourceFilter.addEventListener('change', applyFilters);
    locationFilter.addEventListener('input', applyFilters);
    companyFilter.addEventListener('input', applyFilters);
});

// Handle search form submission
async function handleSearch(e) {
    e.preventDefault();
    
    const formData = new FormData(searchForm);
    const keywords = formData.get('keywords');
    const selectedSources = formData.getAll('sources');
    
    if (!keywords.trim()) {
        showError('Please enter job keywords');
        return;
    }
    
    if (selectedSources.length === 0) {
        showError('Please select at least one job source');
        return;
    }
    
    // Show loading
    showLoading();
    
    try {
        const response = await fetch('/search', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                keywords: keywords,
                sources: selectedSources
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        if (data.success) {
            currentJobs = data.jobs;
            filteredJobs = [...currentJobs];
            showResults();
            displayJobs(filteredJobs);
        } else {
            showError(data.error || 'Failed to search for jobs');
        }
        
    } catch (error) {
        console.error('Search error:', error);
        showError('An error occurred while searching for jobs. Please try again.');
    }
}

// Show loading section
function showLoading() {
    hideAllSections();
    loadingSection.classList.remove('hidden');
    
    // Update status text periodically
    const statusText = loadingSection.querySelector('.status-text');
    const statuses = [
        'Initializing search...',
        'Searching TimesJobs...',
        'Searching Naukri...',
        'Searching Shine...',
        'Searching FreshersWorld...',
        'Searching PlacementIndia...',
        'Processing results...'
    ];
    
    let statusIndex = 0;
    const statusInterval = setInterval(() => {
        if (statusIndex < statuses.length) {
            statusText.textContent = statuses[statusIndex];
            statusIndex++;
        } else {
            clearInterval(statusInterval);
        }
    }, 2000);
}

// Show results section
function showResults() {
    hideAllSections();
    resultsSection.classList.remove('hidden');
    updateJobCount();
}

// Show error section
function showError(message) {
    hideAllSections();
    errorSection.classList.remove('hidden');
    document.getElementById('errorMessage').textContent = message;
}

// Hide all sections
function hideAllSections() {
    loadingSection.classList.add('hidden');
    resultsSection.classList.add('hidden');
    errorSection.classList.add('hidden');
}

// Display jobs in the UI
function displayJobs(jobs) {
    jobsList.innerHTML = '';
    
    if (jobs.length === 0) {
        jobsList.innerHTML = `
            <div class="no-results">
                <i class="fas fa-search"></i>
                <h3>No jobs found</h3>
                <p>Try adjusting your search criteria or filters</p>
            </div>
        `;
        return;
    }
    
    const template = document.getElementById('jobCardTemplate');
    
    jobs.forEach(job => {
        const jobCard = template.content.cloneNode(true);
        
        // Fill in job data
        jobCard.querySelector('.job-title').textContent = job.Position || 'N/A';
        jobCard.querySelector('.job-source').textContent = job.Source || 'Unknown';
        jobCard.querySelector('.company-name').textContent = job.Company || 'N/A';
        jobCard.querySelector('.location-text').textContent = job.Location || 'N/A';
        jobCard.querySelector('.skills-text').textContent = job.Skills || 'N/A';
        
        // Set job link
        const viewBtn = jobCard.querySelector('.view-job-btn');
        if (job.Link && job.Link !== 'N/A') {
            viewBtn.href = job.Link;
        } else {
            viewBtn.style.display = 'none';
        }
        
        // Add source-specific styling
        const sourceBadge = jobCard.querySelector('.job-source');
        sourceBadge.className = `job-source source-${job.Source?.toLowerCase()}`;
        
        jobsList.appendChild(jobCard);
    });
}

// Apply filters
function applyFilters() {
    const sourceValue = sourceFilter.value.toLowerCase();
    const locationValue = locationFilter.value.toLowerCase();
    const companyValue = companyFilter.value.toLowerCase();
    
    filteredJobs = currentJobs.filter(job => {
        const sourceMatch = !sourceValue || job.Source?.toLowerCase().includes(sourceValue);
        const locationMatch = !locationValue || job.Location?.toLowerCase().includes(locationValue);
        const companyMatch = !companyValue || job.Company?.toLowerCase().includes(companyValue);
        
        return sourceMatch && locationMatch && companyMatch;
    });
    
    displayJobs(filteredJobs);
    updateJobCount();
}

// Update job count display
function updateJobCount() {
    totalJobsSpan.textContent = filteredJobs.length;
}

// Download Excel file
async function downloadExcel() {
    if (filteredJobs.length === 0) {
        alert('No jobs to download');
        return;
    }
    
    try {
        const response = await fetch('/download', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                jobs: filteredJobs
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `jobs_${new Date().toISOString().split('T')[0]}.xlsx`;
        document.body.appendChild(a);
        a.click();
        window.URL.revokeObjectURL(url);
        document.body.removeChild(a);
        
    } catch (error) {
        console.error('Download error:', error);
        alert('Failed to download Excel file. Please try again.');
    }
}

// Clear results
function clearResults() {
    currentJobs = [];
    filteredJobs = [];
    searchForm.reset();
    hideAllSections();
    
    // Reset filters
    sourceFilter.value = '';
    locationFilter.value = '';
    companyFilter.value = '';
}

// Utility function to show notifications
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.classList.add('show');
    }, 100);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.classList.remove('show');
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Add CSS for notifications
const notificationStyles = `
    .notification {
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        border-radius: 8px;
        color: white;
        font-weight: 600;
        z-index: 1000;
        transform: translateX(100%);
        transition: transform 0.3s ease;
    }
    
    .notification.show {
        transform: translateX(0);
    }
    
    .notification-info {
        background: #667eea;
    }
    
    .notification-success {
        background: #28a745;
    }
    
    .notification-error {
        background: #dc3545;
    }
    
    .no-results {
        text-align: center;
        padding: 60px 20px;
        color: #6c757d;
    }
    
    .no-results i {
        font-size: 3rem;
        margin-bottom: 20px;
        color: #ddd;
    }
    
    .no-results h3 {
        margin-bottom: 10px;
        color: #333;
    }
    
    .source-timesjobs {
        background: #ff6b35;
    }
    
    .source-naukri {
        background: #ff6b35;
    }
    
    .source-shine {
        background: #ffd700;
        color: #333;
    }
    
    .source-freshersworld {
        background: #4caf50;
    }
    
    .source-placementindia {
        background: #2196f3;
    }
`;

// Inject notification styles
const styleSheet = document.createElement('style');
styleSheet.textContent = notificationStyles;
document.head.appendChild(styleSheet);
