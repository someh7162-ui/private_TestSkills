from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import json
import time

options = Options()
options.add_argument('--headless')
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36')

driver = webdriver.Chrome(options=options)

try:
    print("正在访问今日头条...")
    driver.get('https://www.toutiao.com/')
    time.sleep(5)
    
    print("\n=== 页面标题 ===")
    print(driver.title)
    
    print("\n=== 查找热榜元素 ===")
    
    hot_news = []
    
    try:
        hot_items = driver.find_elements(By.CSS_SELECTOR, '[class*="hot"], [class*="trending"], [class*="rank"]')
        print(f"找到 {len(hot_items)} 个可能的热榜元素")
    except Exception as e:
        print(f"查找热榜元素失败: {e}")
    
    try:
        all_links = driver.find_elements(By.TAG_NAME, 'a')
        print(f"\n页面上共有 {len(all_links)} 个链接")
        
        print("\n=== 页面源码片段 ===")
        page_source = driver.page_source
        
        if '热榜' in page_source or 'trending' in page_source.lower():
            print("页面中包含热榜相关内容")
        
        print("\n=== 尝试获取所有新闻链接 ===")
        news_links = []
        for link in all_links:
            try:
                href = link.get_attribute('href')
                text = link.text.strip()
                if href and text and 'toutiao.com' in href and len(text) > 5:
                    news_links.append({'title': text, 'url': href})
            except:
                pass
        
        print(f"\n找到 {len(news_links)} 个新闻链接")
        for i, item in enumerate(news_links[:20], 1):
            print(f"{i}. {item['title'][:50]}... -> {item['url'][:60]}...")
            
    except Exception as e:
        print(f"获取链接失败: {e}")
    
    print("\n=== 执行JavaScript获取数据 ===")
    
    js_result = driver.execute_script('''
        let results = {
            hot: [],
            news: []
        };
        
        let allElements = document.querySelectorAll('*');
        let hotKeywords = ['热榜', 'trending', 'hot', 'rank', '榜单'];
        
        allElements.forEach(el => {
            let text = el.innerText || '';
            let className = el.className || '';
            
            if (hotKeywords.some(k => className.toLowerCase().includes(k))) {
                let links = el.querySelectorAll('a');
                links.forEach(link => {
                    let title = link.innerText.trim();
                    let url = link.href;
                    if (title && url && title.length > 2) {
                        results.hot.push({title: title, url: url});
                    }
                });
            }
        });
        
        let mainContent = document.querySelector('main') || document.body;
        let allLinks = mainContent.querySelectorAll('a[href*="article"], a[href*="toutiao.com"]');
        
        allLinks.forEach(link => {
            let title = link.innerText.trim();
            let url = link.href;
            if (title && url && title.length > 5 && !results.news.find(n => n.url === url)) {
                results.news.push({title: title, url: url});
            }
        });
        
        return results;
    ''')
    
    print("\n=== JavaScript获取的热榜数据 ===")
    if js_result and js_result.get('hot'):
        for i, item in enumerate(js_result['hot'][:15], 1):
            print(f"{i}. {item['title'][:40]} -> {item['url'][:50]}...")
    else:
        print("未获取到热榜数据")
    
    print("\n=== JavaScript获取的新闻数据 ===")
    if js_result and js_result.get('news'):
        for i, item in enumerate(js_result['news'][:15], 1):
            print(f"{i}. {item['title'][:40]} -> {item['url'][:50]}...")
    else:
        print("未获取到新闻数据")
    
    print("\n=== 保存完整页面源码用于分析 ===")
    with open('toutiao_page.html', 'w', encoding='utf-8') as f:
        f.write(driver.page_source)
    print("页面源码已保存到 toutiao_page.html")
    
    with open('toutiao_data.json', 'w', encoding='utf-8') as f:
        json.dump(js_result, f, ensure_ascii=False, indent=2)
    print("数据已保存到 toutiao_data.json")

finally:
    driver.quit()
    print("\n浏览器已关闭")
