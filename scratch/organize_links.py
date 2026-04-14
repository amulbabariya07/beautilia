import os
import re

base_path = "/home/sismatix/Downloads/beautilia"
pages_dir = os.path.join(base_path, "pages")
index_path = os.path.join(base_path, "index.html")

# List of pages moved to pages/
moved_pages = [
    "about-us.html", "account-login.html", "blog-details.html", "blog-left-sidebar.html",
    "blog-right-sidebar.html", "blog.html", "contact.html", "faq.html", "index-two.html",
    "my-account.html", "page-not-found.html", "product-cart.html", "product-checkout.html",
    "product-compare.html", "product-details-affiliate.html", "product-details-group.html",
    "product-details-normal.html", "product-details.html", "product-four-columns.html",
    "product-left-sidebar.html", "product-right-sidebar.html", "product-wishlist.html", "product.html"
]

def update_index():
    with open(index_path, 'r') as f:
        content = f.read()
    
    for page in moved_pages:
        # Replace href="page.html" with href="pages/page.html"
        content = content.replace(f'href="{page}"', f'href="pages/{page}"')
        content = content.replace(f"href='{page}'", f"href='pages/{page}'")
        content = content.replace(f'href="./{page}"', f'href="pages/{page}"')
        content = content.replace(f"href='./{page}'", f"href='pages/{page}'")

    with open(index_path, 'w') as f:
        f.write(content)

def update_pages():
    for page_file in moved_pages:
        file_path = os.path.join(pages_dir, page_file)
        if not os.path.exists(file_path):
            continue
            
        with open(file_path, 'r') as f:
            content = f.read()
        
        # 1. Update links to index.html
        content = content.replace('href="index.html"', 'href="../index.html"')
        content = content.replace("href='index.html'", "href='../index.html'")
        content = content.replace('href="./index.html"', 'href="../index.html"')
        content = content.replace("href='./index.html'", "href='../index.html'")
        
        # 2. Update assets paths (href and src)
        # Match assets/ or ./assets/
        content = re.sub(r'(href|src)=["\']\./assets/', r'\1="../assets/', content)
        content = re.sub(r'(href|src)=["\']assets/', r'\1="../assets/', content)
        
        # 3. Update any other assets like favicon or images that don't start with assets/ if any
        # (Based on list_dir, they are all in assets/)
        
        with open(file_path, 'w') as f:
            f.write(content)

if __name__ == "__main__":
    update_index()
    update_pages()
    print("Done organizing and updating links.")
