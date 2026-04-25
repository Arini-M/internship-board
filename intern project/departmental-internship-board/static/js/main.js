/* 
// Main JavaScript file for Internship Board Application

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize form validation
    initializeFormValidation();
    
    // Initialize search functionality
    initializeSearch();
    
    // Initialize filter functionality
    initializeFilters();
    
    // Initialize application form enhancements
    initializeApplicationForm();
    
    // Initialize responsive features
    initializeResponsiveFeatures();
});

// Initialize Bootstrap tooltips
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    const tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Form validation enhancements
function initializeFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');
    
    Array.prototype.slice.call(forms).forEach(function (form) {
        form.addEventListener('submit', function (event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            
            form.classList.add('was-validated');
        }, false);
    });
    
    // Real-time validation for specific fields
    const emailInputs = document.querySelectorAll('input[type="email"]');
    emailInputs.forEach(function(input) {
        input.addEventListener('blur', function() {
            validateEmail(this);
        });
    });
    
    const cgpaInputs = document.querySelectorAll('input[name="cgpa"]');
    cgpaInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            validateCGPA(this);
        });
    });
}

// Email validation
function validateEmail(input) {
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    const isValid = emailPattern.test(input.value);
    
    if (isValid) {
        input.classList.remove('is-invalid');
        input.classList.add('is-valid');
    } else {
        input.classList.remove('is-valid');
        input.classList.add('is-invalid');
    }
}

// CGPA validation
function validateCGPA(input) {
    const cgpa = parseFloat(input.value);
    const minCGPA = parseFloat(input.getAttribute('data-min-cgpa')) || 0;
    
    if (cgpa >= minCGPA && cgpa <= 10) {
        input.classList.remove('is-invalid');
        input.classList.add('is-valid');
    } else {
        input.classList.remove('is-valid');
        input.classList.add('is-invalid');
    }
}

// Search functionality enhancements
function initializeSearch() {
    const searchInput = document.getElementById('search');
    if (searchInput) {
        let searchTimeout;
        
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(function() {
                // Optional: Add real-time search suggestions
                highlightSearchResults(searchInput.value);
            }, 300);
        });
    }
}

// Highlight search results
function highlightSearchResults(query) {
    if (!query) return;
    
    const internshipCards = document.querySelectorAll('.internship-card');
    internshipCards.forEach(function(card) {
        const title = card.querySelector('.card-title');
        const company = card.querySelector('.card-subtitle');
        const description = card.querySelector('.card-text');
        
        if (title && company && description) {
            const titleText = title.textContent.toLowerCase();
            const companyText = company.textContent.toLowerCase();
            const descriptionText = description.textContent.toLowerCase();
            const queryLower = query.toLowerCase();
            
            if (titleText.includes(queryLower) || 
                companyText.includes(queryLower) || 
                descriptionText.includes(queryLower)) {
                card.style.display = 'block';
                card.classList.add('search-highlight');
            } else {
                card.classList.remove('search-highlight');
            }
        }
    });
}

// Filter functionality
function initializeFilters() {
    const filterForm = document.querySelector('form[action*="index"]');
    if (filterForm) {
        const filterInputs = filterForm.querySelectorAll('select, input');
        
        filterInputs.forEach(function(input) {
            input.addEventListener('change', function() {
                // Add loading state
                showLoadingState();
                
                // Auto-submit form after short delay
                setTimeout(function() {
                    filterForm.submit();
                }, 100);
            });
        });
    }
}

// Show loading state
function showLoadingState() {
    const loadingOverlay = document.createElement('div');
    loadingOverlay.className = 'loading-overlay';
    loadingOverlay.innerHTML = `
        <div class="loading-spinner">
            <div class="spinner-border text-primary" role="status">
                <span class="visually-hidden">Loading...</span>
            </div>
        </div>
    `;
    document.body.appendChild(loadingOverlay);
    
    // Remove loading state after 2 seconds
    setTimeout(function() {
        if (loadingOverlay.parentNode) {
            loadingOverlay.parentNode.removeChild(loadingOverlay);
        }
    }, 2000);
}

// Application form enhancements
function initializeApplicationForm() {
    const applicationForm = document.querySelector('form[action*="apply"]');
    if (applicationForm) {
        // Character counters for text areas
        const textareas = applicationForm.querySelectorAll('textarea');
        textareas.forEach(function(textarea) {
            addCharacterCounter(textarea);
        });
        
        // Skill tags input enhancement
        const skillsInput = document.querySelector('input[name="skills"]');
        if (skillsInput) {
            enhanceSkillsInput(skillsInput);
        }
        
        // CGPA requirement check
        const cgpaInput = document.querySelector('input[name="cgpa"]');
        if (cgpaInput) {
            const minCGPA = parseFloat(document.querySelector('[data-min-cgpa]')?.getAttribute('data-min-cgpa'));
            if (minCGPA) {
                cgpaInput.setAttribute('data-min-cgpa', minCGPA);
                cgpaInput.addEventListener('input', function() {
                    checkCGPARequirement(this, minCGPA);
                });
            }
        }
    }
}

// Add character counter to textarea
function addCharacterCounter(textarea) {
    const maxLength = parseInt(textarea.getAttribute('maxlength')) || 1000;
    const counter = document.createElement('div');
    counter.className = 'character-counter text-muted small';
    counter.textContent = `0/${maxLength} characters`;
    
    textarea.parentNode.insertBefore(counter, textarea.nextSibling);
    
    textarea.addEventListener('input', function() {
        const currentLength = this.value.length;
        counter.textContent = `${currentLength}/${maxLength} characters`;
        
        if (currentLength > maxLength * 0.9) {
            counter.classList.add('text-warning');
        } else {
            counter.classList.remove('text-warning');
        }
    });
}

// Enhance skills input with tags
function enhanceSkillsInput(input) {
    const skillsContainer = document.createElement('div');
    skillsContainer.className = 'skills-tags mt-2';
    input.parentNode.insertBefore(skillsContainer, input.nextSibling);
    
    input.addEventListener('input', function() {
        const skills = this.value.split(',').map(skill => skill.trim()).filter(skill => skill.length > 0);
        updateSkillsTags(skillsContainer, skills);
    });
    
    input.addEventListener('blur', function() {
        // Clean up the input value
        const cleanedSkills = this.value.split(',').map(skill => skill.trim()).filter(skill => skill.length > 0);
        this.value = cleanedSkills.join(', ');
    });
}

// Update skills tags display
function updateSkillsTags(container, skills) {
    container.innerHTML = '';
    skills.forEach(function(skill) {
        const tag = document.createElement('span');
        tag.className = 'badge bg-primary me-1 mb-1';
        tag.textContent = skill;
        container.appendChild(tag);
    });
}

// Check CGPA requirement
function checkCGPARequirement(input, minCGPA) {
    const userCGPA = parseFloat(input.value);
    const feedbackDiv = input.parentNode.querySelector('.cgpa-feedback') || document.createElement('div');
    feedbackDiv.className = 'cgpa-feedback small mt-1';
    
    if (!input.parentNode.querySelector('.cgpa-feedback')) {
        input.parentNode.appendChild(feedbackDiv);
    }
    
    if (userCGPA < minCGPA) {
        feedbackDiv.innerHTML = `<span class="text-danger"><i class="fas fa-exclamation-triangle"></i> CGPA below minimum requirement (${minCGPA})</span>`;
        input.classList.add('is-invalid');
    } else if (userCGPA >= minCGPA) {
        feedbackDiv.innerHTML = `<span class="text-success"><i class="fas fa-check-circle"></i> CGPA meets requirement</span>`;
        input.classList.remove('is-invalid');
        input.classList.add('is-valid');
    } else {
        feedbackDiv.innerHTML = '';
        input.classList.remove('is-invalid', 'is-valid');
    }
}

// Responsive features
function initializeResponsiveFeatures() {
    // Mobile-friendly card interactions
    const cards = document.querySelectorAll('.internship-card');
    cards.forEach(function(card) {
        card.addEventListener('touchstart', function() {
            this.style.transform = 'scale(0.98)';
        });
        
        card.addEventListener('touchend', function() {
            this.style.transform = '';
        });
    });
    
    // Responsive table handling
    const tables = document.querySelectorAll('table');
    tables.forEach(function(table) {
        const wrapper = document.createElement('div');
        wrapper.className = 'table-responsive';
        table.parentNode.insertBefore(wrapper, table);
        wrapper.appendChild(table);
    });
}

// Utility functions
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-dismiss after 5 seconds
        setTimeout(function() {
            if (alertDiv.parentNode) {
                alertDiv.classList.remove('show');
                setTimeout(function() {
                    if (alertDiv.parentNode) {
                        alertDiv.parentNode.removeChild(alertDiv);
                    }
                }, 150);
            }
        }, 5000);
    }
}

// Smooth scrolling for internal links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Form submission confirmations
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
        if (this.dataset.confirm) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
            }
        }
    });
});

// Auto-save form data (for long forms)
function initializeAutoSave() {
    const forms = document.querySelectorAll('form[data-autosave]');
    forms.forEach(function(form) {
        const formId = form.getAttribute('data-autosave');
        
        // Load saved data
        loadFormData(form, formId);
        
        // Save data on input
        form.addEventListener('input', function() {
            saveFormData(form, formId);
        });
    });
}

// Save form data to localStorage
function saveFormData(form, formId) {
    const formData = new FormData(form);
    const data = {};
    
    for (let [key, value] of formData.entries()) {
        data[key] = value;
    }
    
    localStorage.setItem(`form_${formId}`, JSON.stringify(data));
}

// Load form data from localStorage
function loadFormData(form, formId) {
    const savedData = localStorage.getItem(`form_${formId}`);
    if (savedData) {
        const data = JSON.parse(savedData);
        
        Object.keys(data).forEach(function(key) {
            const input = form.querySelector(`[name="${key}"]`);
            if (input && input.type !== 'file') {
                input.value = data[key];
            }
        });
    }
}

// Clear saved form data
function clearFormData(formId) {
    localStorage.removeItem(`form_${formId}`);
}

// Add loading states to buttons
document.querySelectorAll('button[type="submit"]').forEach(button => {
    button.addEventListener('click', function() {
        const originalText = this.innerHTML;
        this.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';
        this.disabled = true;
        
        // Re-enable after 5 seconds as fallback
        setTimeout(() => {
            this.innerHTML = originalText;
            this.disabled = false;
        }, 5000);
    });
});

// Initialize auto-save on page load
document.addEventListener('DOMContentLoaded', function() {
    initializeAutoSave();
});
*/