import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

menu_js = '''
    <script>
        // Mobile Menu Toggle
        const hamburger = document.querySelector(".hamburger");
        const navLinks = document.querySelector(".nav-links");
        
        if (hamburger) {
            hamburger.addEventListener("click", () => {
                hamburger.classList.toggle("active");
                navLinks.classList.toggle("active");
            });
        }
        
        document.querySelectorAll(".nav-links a").forEach(n => n.addEventListener("click", () => {
            if (hamburger) {
                hamburger.classList.remove("active");
                navLinks.classList.remove("active");
            }
        }));
    </script>
</body>'''

html = html.replace('</body>', menu_js)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
