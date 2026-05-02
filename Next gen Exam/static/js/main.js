document.addEventListener('DOMContentLoaded', () => {
    // 1. Logout confirmation
    const logoutLinks = document.querySelectorAll('.logout-link');
    
    logoutLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const confirmLogout = confirm("are u sure u want to logout");
            if (confirmLogout) {
                window.location.href = link.href;
            }
        });
    });

    // 2. Theme Toggle (Light/Dark Mode)
    const themeToggleBtn = document.getElementById('theme-toggle');
    
    // Check if user has a saved preference, otherwise default to "dark"
    const currentTheme = localStorage.getItem('theme') || 'dark';
    
    // Set the initial theme
    document.documentElement.setAttribute('data-theme', currentTheme);

    // Toggle theme on click
    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            let theme = document.documentElement.getAttribute('data-theme');
            
            // Toggle logic
            if (theme === 'dark') {
                theme = 'light';
            } else {
                theme = 'dark';
            }
            
            // Apply theme and save
            document.documentElement.setAttribute('data-theme', theme);
            localStorage.setItem('theme', theme);
        });
    }
});
