"""
FINAL VERSION - Async with regular context (not persistent)
2-3 tabs at once, stable and fast
"""
import asyncio
import json
import time
import os
from datetime import datetime
from playwright.async_api import async_playwright

# Target configuration
TARGETS = [
    {"username": "AishaYesufu", "keyword": "obi", "candidate": "obi"},
    {"username": "SavvyRinu", "keyword": "obi", "candidate": "obi"},
    {"username": "_dinomelaye", "keyword": "atiku", "candidate": "atiku"},
    {"username": "realFFK", "keyword": "atiku", "candidate": "atiku"},
    {"username": "fkeyamo", "keyword": "tinubu", "candidate": "tinubu"},
    {"username": "DavidHundeyin", "keyword": "obi", "candidate": "obi"},
    {"username": "pamilerin", "keyword": "obi", "candidate": "obi"},
    {"username": "Omojuwa", "keyword": "tinubu", "candidate": "tinubu"},
    {"username": "BwalaDaniel", "keyword": "atiku", "candidate": "atiku"},
    {"username": "seyilaw1", "keyword": "tinubu", "candidate": "tinubu"},
]

DATE_START = "2022-05-01"
DATE_END = "2023-03-31"
MAX_POSTS_PER_USER = 50
MAX_COMMENTS_PER_POST = 50
MAX_CONCURRENT = 2  # Number of users to process at once

async def search_user_posts(page, username, keyword, max_posts=50):
    """Search for posts by a specific user"""
    search_query = f"from:{username} {keyword} since:{DATE_START} until:{DATE_END}"
    search_url = f"https://twitter.com/search?q={search_query}&src=typed_query&f=live"
    
    await page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
    await asyncio.sleep(2)
    
    tweet_urls = []
    seen_urls = set()
    scroll_attempts = 0
    max_scrolls = 30
    
    while len(tweet_urls) < max_posts and scroll_attempts < max_scrolls:
        articles = await page.locator('article[data-testid="tweet"]').all()
        
        for article in articles:
            try:
                links = await article.locator('a[href*="/status/"]').all()
                for link in links:
                    href = await link.get_attribute('href')
                    if href and '/status/' in href and '/photo/' not in href and '/video/' not in href:
                        full_url = f"https://twitter.com{href}" if href.startswith('/') else href
                        full_url = full_url.split('?')[0]
                        
                        if full_url not in seen_urls and '/status/' in full_url:
                            seen_urls.add(full_url)
                            tweet_urls.append(full_url)
                            
                            if len(tweet_urls) >= max_posts:
                                break
            except:
                continue
        
        if len(tweet_urls) >= max_posts:
            break
        
        await page.evaluate("window.scrollBy(0, 1000)")
        await asyncio.sleep(1.0)
        scroll_attempts += 1
    
    return tweet_urls[:max_posts]

async def scrape_post_with_comments(page, post_url, username, keyword, candidate):
    """Scrape a post and all its comments"""
    try:
        await page.goto(post_url, wait_until="domcontentloaded", timeout=60000)
        await asyncio.sleep(2)
        
        # Scroll to load comments
        for _ in range(3):
            await page.evaluate("window.scrollBy(0, 1000)")
            await asyncio.sleep(0.8)
        
        post_data = {
            "url": post_url,
            "target_username": username,
            "search_keyword": keyword,
            "candidate": candidate,
            "scraped_at": datetime.now().isoformat(),
            "main_post": {},
            "comments": []
        }
        
        # Extract main post
        try:
            main_tweets = await page.locator('article[data-testid="tweet"]').all()
            if not main_tweets:
                return None
            main_tweet = main_tweets[0]
            
            post_data["main_post"] = {"text": "", "author_username": "", "timestamp": ""}
            
            text_elem = main_tweet.locator('[data-testid="tweetText"]')
            if await text_elem.count() > 0:
                post_data["main_post"]["text"] = await text_elem.inner_text()
            
            time_elem = main_tweet.locator('time')
            if await time_elem.count() > 0:
                post_data["main_post"]["timestamp"] = await time_elem.get_attribute('datetime') or ""
            
        except:
            pass
        
        # Extract comments
        try:
            comment_articles = await page.locator('article[data-testid="tweet"]').all()
            
            for article in comment_articles[1:]:
                if len(post_data["comments"]) >= MAX_COMMENTS_PER_POST:
                    break
                
                try:
                    comment = {"text": "", "timestamp": ""}
                    
                    text_elem = article.locator('[data-testid="tweetText"]')
                    if await text_elem.count() > 0:
                        comment["text"] = await text_elem.inner_text()
                    
                    if comment["text"]:
                        post_data["comments"].append(comment)
                except:
                    continue
        except:
            pass
        
        return post_data
    except:
        return None

async def scrape_user(context, target, target_num, total_targets):
    """Scrape one user in their own tab"""
    print(f"\n[{target_num}/{total_targets}] 🚀 @{target['username']} | {target['candidate']}")
    
    page = await context.new_page()
    user_data = []
    
    try:
        # Search for posts
        post_urls = await search_user_posts(page, target['username'], target['keyword'], MAX_POSTS_PER_USER)
        print(f"  ✓ Found {len(post_urls)} posts")
        
        if post_urls:
            # Scrape each post
            for i, url in enumerate(post_urls, 1):
                if i % 10 == 0:
                    print(f"    Progress: {i}/{len(post_urls)}")
                
                data = await scrape_post_with_comments(page, url, target['username'], target['keyword'], target['candidate'])
                if data:
                    user_data.append(data)
                await asyncio.sleep(0.5)
            
            print(f"  ✅ Completed: {len(user_data)} posts")
        
        return {'username': target['username'], 'data': user_data, 'success': True}
        
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return {'username': target['username'], 'data': user_data, 'success': False}
    finally:
        await page.close()

async def main():
    print("=" * 70)
    print(f"ASYNC SCRAPER - {MAX_CONCURRENT} tabs at once")
    print("=" * 70)
    print(f"Targets: {len(TARGETS)} users")
    print(f"Date range: {DATE_START} to {DATE_END}")
    print("=" * 70)
    
    # Check checkpoint
    checkpoint_file = "checkpoint_progress.json"
    completed_users = []
    all_data = []
    
    if os.path.exists(checkpoint_file):
        with open(checkpoint_file, 'r', encoding='utf-8') as f:
            checkpoint = json.load(f)
            completed_users = checkpoint.get('completed_users', [])
            all_data = checkpoint.get('data', [])
        print(f"\n✓ Checkpoint: {len(completed_users)} users done")
    
    remaining_targets = [t for t in TARGETS if t['username'] not in completed_users]
    if not remaining_targets:
        print("\n✓ All done!")
        return
    
    input("\nPress Enter to start...")
    
    async with async_playwright() as p:
        try:
            print("\nLaunching browser...")
            # Use persistent context with saved profile (secure login)
            context = await p.chromium.launch_persistent_context(
                user_data_dir="./twitter_profile",
                headless=False,
                args=['--disable-blink-features=AutomationControlled'],
                viewport={'width': 1280, 'height': 720}
            )
            
            # Check login
            page = context.pages[0] if context.pages else await context.new_page()
            print("Checking Twitter login...")
            await page.goto("https://twitter.com/home", timeout=60000)
            await asyncio.sleep(3)
            
            if await page.locator('a[href="/login"]').count() > 0:
                print("\n⚠️  Please log into Twitter")
                input("Press Enter after logging in...")
                await page.goto("https://twitter.com/home", timeout=60000)
                await asyncio.sleep(3)
            
            await page.close()
            print("\n✓ Starting collection...\n")
            start_time = time.time()
            
            # Process in batches
            for batch_start in range(0, len(remaining_targets), MAX_CONCURRENT):
                batch = remaining_targets[batch_start:batch_start + MAX_CONCURRENT]
                
                print(f"\n{'='*70}")
                print(f"BATCH: Processing {len(batch)} users")
                print(f"{'='*70}")
                
                # Create tasks for this batch
                tasks = []
                for i, target in enumerate(batch):
                    target_num = len(completed_users) + batch_start + i + 1
                    tasks.append(scrape_user(context, target, target_num, len(TARGETS)))
                
                # Run batch
                results = await asyncio.gather(*tasks)
                
                # Save results
                for result in results:
                    if result['success']:
                        all_data.extend(result['data'])
                        completed_users.append(result['username'])
                
                # Save checkpoint
                checkpoint = {
                    'completed_users': completed_users,
                    'data': all_data,
                    'last_updated': datetime.now().isoformat()
                }
                with open(checkpoint_file, 'w', encoding='utf-8') as f:
                    json.dump(checkpoint, f, indent=2, ensure_ascii=False)
                print(f"\n✓ Checkpoint saved ({len(completed_users)}/{len(TARGETS)})")
                
                if batch_start + MAX_CONCURRENT < len(remaining_targets):
                    await asyncio.sleep(2)
            
            elapsed = time.time() - start_time
            
            # Save final
            output_file = f"targeted_election_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(all_data, f, indent=2, ensure_ascii=False)
            
            if os.path.exists(checkpoint_file):
                os.remove(checkpoint_file)
            
            # Summary
            total_posts = len(all_data)
            total_comments = sum(len(d['comments']) for d in all_data)
            
            print(f"\n{'='*70}")
            print(f"✅ COMPLETE!")
            print(f"{'='*70}")
            print(f"Posts: {total_posts} | Comments: {total_comments}")
            print(f"Time: {elapsed/60:.1f} min | File: {output_file}")
            print(f"{'='*70}")
            
            await context.close()
            
        except KeyboardInterrupt:
            print("\n\n⚠️  Stopped. Progress saved.")
        except Exception as e:
            print(f"\n✗ Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
