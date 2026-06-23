import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

nav_pattern = r'<nav class="navbar">.*?</nav>'
new_nav = '''<nav class="navbar">
        <a href="#" class="logo" style="text-decoration: none; display: flex; align-items: center; z-index: 200;">
            <span style="font-size:22px; font-weight:800; color:#fff; letter-spacing:1px; font-family:'Inter',sans-serif; text-align:left; line-height:1.2; display:flex; gap:6px;">LUMEN <span style="color:#f9d976;">STRATEGIC</span></span>
        </a>
        
        <div class="nav-right-container">
            <ul class="nav-links">
                <li><a href="#about" data-i18n="nav-about">About</a></li>
                <li><a href="#services" data-i18n="nav-services">Services</a></li>
                <li><a href="#criteria" data-i18n="nav-criteria">Criteria</a></li>
                <li><a href="#contact" data-i18n="nav-contact">Contact</a></li>
            </ul>
            
            <div id="langToggle" class="lang-toggle-btn" onclick="toggleLanguage()">
                <span id="lang-en-btn" style="color:#fff; font-weight:700;">EN</span> 
                <span style="opacity:0.3; margin:0 2px;">|</span> 
                <span id="lang-zh-btn" style="color:rgba(255,255,255,0.5);">中</span>
            </div>

            <!-- Mobile Hamburger Icon -->
            <div class="hamburger">
                <span class="bar"></span>
                <span class="bar"></span>
                <span class="bar"></span>
            </div>
        </div>
    </nav>'''

content = re.sub(nav_pattern, new_nav, content, flags=re.DOTALL)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
