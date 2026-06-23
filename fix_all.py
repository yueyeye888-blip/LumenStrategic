import re

# 1. --------- 处理 index.html ---------
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1.1 删除 04 项目块并重排 05->04, 06->05
pattern_04 = r'\s*<div class="criteria-item">\s*<div class="criteria-number">04</div>\s*<div class="criteria-text">\s*<div class="criteria-label" data-i18n="crit-lbl-4"></div>\s*<p data-i18n="crit-p-4"></p>\s*</div>\s*</div>'
html = re.sub(pattern_04, '', html)

html = html.replace('<div class="criteria-number">05</div>', '<div class="criteria-number">04</div>')
html = html.replace('data-i18n="crit-lbl-5"', 'data-i18n="crit-lbl-4"')
html = html.replace('data-i18n="crit-p-5"', 'data-i18n="crit-p-4"')

html = html.replace('<div class="criteria-number">06</div>', '<div class="criteria-number">05</div>')
html = html.replace('data-i18n="crit-lbl-6"', 'data-i18n="crit-lbl-5"')
html = html.replace('data-i18n="crit-p-6"', 'data-i18n="crit-p-5"')

# 1.2 修复导航栏：插入汉堡按钮 (在语言切换按钮后面)
nav_right_pattern = r'<div style="display: flex; align-items: center; gap: 30px;">(.*?)</div>\s*</nav>'
nav_right_new = r'''<div class="nav-right-wrap" style="display: flex; align-items: center; gap: 30px;">\1
            <div class="hamburger" id="mobile-menu-btn">
                <span></span><span></span><span></span>
            </div>
        </div>
    </nav>'''
html = re.sub(nav_right_pattern, nav_right_new, html, flags=re.DOTALL)

# 1.3 增加移动端导航点击的 JS 控制脚本
js_mobile = '''
    <script>
        const btn = document.getElementById('mobile-menu-btn');
        const links = document.querySelector('.nav-links');
        if(btn) {
            btn.addEventListener('click', function() {
                this.classList.toggle('open');
                links.classList.toggle('open');
                if(links.classList.contains('open')){
                    document.body.style.overflow = 'hidden'; // 防止背景滚动
                } else {
                    document.body.style.overflow = '';
                }
            });
            // 点击任何链接后自动收起
            const items = links.querySelectorAll('a');
            items.forEach(item => {
                item.addEventListener('click', () => {
                    btn.classList.remove('open');
                    links.classList.remove('open');
                    document.body.style.overflow = '';
                });
            });
        }
    </script>
</body>'''
html = html.replace('</body>', js_mobile)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

# 2. --------- 处理 css/main.css ---------
with open('css/main.css', 'a', encoding='utf-8') as f:
    f.write('''
/* --- Hamburger Menu & Mobile Nav (c.capital style) --- */
.hamburger {
    display: none;
    flex-direction: column;
    justify-content: space-between;
    width: 26px;
    height: 18px;
    cursor: pointer;
    z-index: 1000;
}
.hamburger span {
    display: block;
    width: 100%;
    height: 2px;
    background-color: #fff;
    transition: all 0.3s ease-in-out;
    border-radius: 2px;
}

@media (max-width: 900px) {
    .nav-right-wrap { gap: 15px !important; }
    .hamburger {
        display: flex;
    }
    .hamburger.open span:nth-child(1) {
        transform: translateY(8px) rotate(45deg);
    }
    .hamburger.open span:nth-child(2) {
        opacity: 0;
    }
    .hamburger.open span:nth-child(3) {
        transform: translateY(-8px) rotate(-45deg);
    }
    
    .nav-links {
        position: fixed;
        top: 0; 
        right: -100%; /* 默认全屏且滑出屏幕右侧隐藏 */
        width: 100vw;
        height: 100vh;
        background-color: #040812; /* 干净纯粹的全屏深色背景 */
        flex-direction: column;
        justify-content: center;
        align-items: center;
        gap: 40px !important;
        transition: right 0.4s cubic-bezier(0.77, 0, 0.175, 1);
        z-index: 999;
    }
    .nav-links.open {
        right: 0;
    }
    .nav-links a {
        font-size: 24px;
        font-weight: 600;
        letter-spacing: 2px;
    }
}
''')

# 3. --------- 处理 js/i18n.js ---------
with open('js/i18n.js', 'r', encoding='utf-8') as f:
    js_text = f.read()

# 删除原04
js_text = re.sub(r'\s*"crit-lbl-4"[^}]+},\s*"crit-p-4"[^}]+},', '', js_text)
# 把5改4, 6改5
js_text = js_text.replace('"crit-lbl-5"', '"crit-lbl-4"').replace('"crit-p-5"', '"crit-p-4"')
js_text = js_text.replace('"crit-lbl-6"', '"crit-lbl-5"').replace('"crit-p-6"', '"crit-p-5"')

with open('js/i18n.js', 'w', encoding='utf-8') as f:
    f.write(js_text)

print("Rollback and re-optimization successful!")
