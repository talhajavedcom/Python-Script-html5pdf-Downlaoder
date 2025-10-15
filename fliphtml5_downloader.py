#!/usr/bin/env python3
"""
FlipHTML5 Book Downloader
Downloads images from FlipHTML5 and creates a PDF
Based on the working 2024 method
"""

import requests
import json
import os
import re
import img2pdf
from urllib.parse import urlparse

def get_config_data(book_name):
    """Get the config file from FlipHTML5"""
    config_file_url = f'https://online.fliphtml5.com/{book_name}/javascript/config.js'
    
    try:
        print(f"🔍 Fetching config from: {config_file_url}")
        config_file = requests.get(config_file_url)
        config_file.raise_for_status()
        
        # Parse the config file
        config_text = config_file.text
        config_json = config_text.split('= ')[1][:-1]  # Remove the assignment and last semicolon
        config_dict = json.loads(config_json)
        
        return config_dict
    except Exception as e:
        print(f"❌ Error fetching config: {e}")
        return None

def url_crack(book_name, page_data, page_num):
    """Try different URL patterns to find the correct image URL"""
    url_options = {
        0: f'https://online.fliphtml5.com/{book_name}/files/large/{page_data["n"][0]}',
        1: f'https://online.fliphtml5.com/{book_name}/files/page/{page_num + 1}.jpg',
        2: f'https://online.fliphtml5.com/{book_name}{page_data["n"][0][1:]}',
        3: f'https://online.fliphtml5.com/{book_name}/files/large/{page_data["n"][0]}?1738666299&1738666299'
    }
    
    for key, url in url_options.items():
        try:
            print(f"  🔍 Trying URL pattern {key}: {url}")
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                print(f"  ✅ Found working URL: {url}")
                return url
        except Exception as e:
            print(f"  ❌ Pattern {key} failed: {e}")
            continue
    
    return None

def download_images(book_name, config_dict):
    """Download all images from the book"""
    fliphtml5_pages = config_dict['fliphtml5_pages']
    total_pages = len(fliphtml5_pages)
    
    print(f"📚 Book: {config_dict['meta']['title']}")
    print(f"📄 Total pages: {total_pages}")
    
    # Create folder for images
    folder_name = config_dict['meta']['title']
    folder_name = re.sub(r'[<>:"/\\|?*]', '_', folder_name)
    os.makedirs(folder_name, exist_ok=True)
    
    print(f"📁 Saving images to: {folder_name}/")
    
    page_images = []
    failed_pages = []
    
    for page in range(total_pages):
        print(f"\n📄 Downloading Page {page + 1}/{total_pages}...")
        
        page_url = url_crack(book_name, fliphtml5_pages[page], page)
        
        if page_url:
            try:
                file_path = f"{folder_name}/{page + 1}.jpg"
                response = requests.get(page_url, timeout=30)
                response.raise_for_status()
                
                with open(file_path, "wb") as f:
                    f.write(response.content)
                
                page_images.append(response.content)
                print(f"  ✅ Downloaded: {file_path} ({len(response.content)} bytes)")
                
            except Exception as e:
                print(f"  ❌ Failed to download page {page + 1}: {e}")
                failed_pages.append(page + 1)
        else:
            print(f"  ❌ Could not find URL for page {page + 1}")
            failed_pages.append(page + 1)
    
    return page_images, folder_name, failed_pages

def create_pdf(page_images, folder_name):
    """Create PDF from downloaded images"""
    if not page_images:
        print("❌ No images downloaded. Cannot create PDF.")
        return False
    
    try:
        pdf_filename = f"{folder_name}.pdf"
        print(f"\n📄 Creating PDF: {pdf_filename}")
        
        with open(pdf_filename, "wb") as file:
            file.write(img2pdf.convert(page_images))
        
        print(f"✅ PDF created successfully: {pdf_filename}")
        return True
        
    except Exception as e:
        print(f"❌ Error creating PDF: {e}")
        return False

def main():
    print("🚀 FlipHTML5 Book Downloader")
    print("=" * 50)
    
    # Your specific book name from the URL
    book_name = "njldt/hqsn"  # From https://online.fliphtml5.com/njldt/hqsn/
    
    print(f"📚 Book: {book_name}")
    
    # Get config data
    config_dict = get_config_data(book_name)
    if not config_dict:
        print("❌ Failed to get book configuration")
        return
    
    # Download images
    page_images, folder_name, failed_pages = download_images(book_name, config_dict)
    
    # Create PDF
    if page_images:
        success = create_pdf(page_images, folder_name)
        if success:
            print(f"\n🎉 Download complete!")
            print(f"📁 Images saved in: {folder_name}/")
            print(f"📄 PDF saved as: {folder_name}.pdf")
            
            if failed_pages:
                print(f"⚠️ Failed pages: {failed_pages}")
        else:
            print("❌ PDF creation failed")
    else:
        print("❌ No images were downloaded")

if __name__ == "__main__":
    main() 