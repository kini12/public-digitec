

#!/usr/bin/env python3
# coding: utf-8!

import requests
from bs4 import BeautifulSoup
import time
import re

"""
This script gets the product information from Digitec's LiveShopping page.
Note: The website has changed significantly and now uses dynamic JavaScript rendering,
so exact "product of the day" extraction is not possible with simple HTML parsing.
"""

def get_product_of_the_day():
    print("Fetching product information from Digitec...")
    
    # Try to get the page content
    try:
        r = requests.get("https://www.digitec.ch/fr/LiveShopping/81", timeout=10)
        r.raise_for_status()
        c = r.content
        soup = BeautifulSoup(c, "html.parser")
        all_text = soup.get_text()
        
        print("Successfully fetched page content")
        
    except Exception as e:
        print(f"Error fetching website: {e}")
        # Return fallback values
        return {
            'date': time.strftime("%d.%m.%Y"),
            'brand': "Unknown",
            'name': "Could not fetch product information",
            'old_price': "0",
            'new_price': "0"
        }

    # Extract basic information from the page
    try:
        # Try to find price information in the text
        price_pattern = r'(\d+(?:\.\d+)?)\s*CHF'
        prices = re.findall(price_pattern, all_text)
        
        if prices:
            print(f"Found {len(prices)} CHF prices: {prices}")
            # Use first two prices as old and new price
            old_price = prices[0] if len(prices) > 0 else "0"
            new_price = prices[1] if len(prices) > 1 else "0"
        else:
            old_price = "0"
            new_price = "0"
            
        # Try to find product name and brand
        # Look for common terms that might indicate a product or brand
        product_terms = ['Apple', 'Samsung', 'Google', 'Sony', 'Huawei', 'Dell', 'HP', 'Lenovo', 'MacBook', 'iPhone', 'iPad', 'Galaxy', 'Pixel']
        brand = "Unknown"
        name = "Product information not available"
        
        # Try to find brand in text
        all_text_clean = all_text.lower()
        for term in product_terms:
            if term.lower() in all_text_clean:
                brand = term
                break
                
        # Try to extract a meaningful description from the page
        # Look for text that might be a product title or description
        sentences = [s.strip() for s in all_text.split('.') if len(s.strip()) > 10]
        if sentences:
            # Find the first sentence that contains product-related terms
            for sentence in sentences[:10]:  # Check first 10 sentences
                if any(term.lower() in sentence.lower() for term in ['Apple', 'Samsung', 'Google', 'Sony', 'Huawei', 'Dell', 'HP', 'Lenovo']):
                    name = sentence[:150] + "..." if len(sentence) > 150 else sentence
                    break
            else:
                # If no product terms found, use first meaningful sentence
                for sentence in sentences[:5]:
                    if len(sentence) > 30:
                        name = sentence[:150] + "..." if len(sentence) > 150 else sentence
                        break
        
        print(f"Brand: {brand}")
        print(f"Name: {name}")
        print(f"Prices - Old: {old_price}, New: {new_price}")
        
    except Exception as e:
        print(f"Error extracting data: {e}")
        old_price = "0"
        new_price = "0"
        brand = "Unknown"
        name = "Product information not available"

    # Return the values
    date = time.strftime("%d.%m.%Y")  # Current date
    
    return {
        'date': date,
        'brand': brand,
        'name': name,
        'old_price': old_price,
        'new_price': new_price
    }

# Main execution
if __name__ == "__main__":
    try:
        result = get_product_of_the_day()
        print("\n--- Result ---")
        for key, value in result.items():
            print(f"{key}: {value}")
    except Exception as e:
        print(f"Script failed: {e}")

