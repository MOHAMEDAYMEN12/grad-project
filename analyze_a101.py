from bs4 import BeautifulSoup

with open("a101_debug.html", "r", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, 'lxml')

print("Searching for product containers...")
# Look for common product keywords
products = soup.find_all(string=lambda text: text and "Samsung" in text)
for p in products[:3]:
    parent = p.find_parent('div')
    if parent:
        print(f"Found 'Samsung' in: {parent.name} class={parent.get('class')}")
        grandparent = parent.find_parent('li') or parent.find_parent('div')
        if grandparent:
             print(f"  Parent: {grandparent.name} class={grandparent.get('class')}")

print("\nSearching for price containers...")
prices = soup.find_all(string=lambda text: text and "TL" in text)
for p in prices[:3]:
    parent = p.find_parent('div') or p.find_parent('span')
    if parent:
        print(f"Found 'TL' in: {parent.name} class={parent.get('class')}")
