import os
from bs4 import BeautifulSoup
import xml.etree.ElementTree as ET
from datetime import datetime

def create_item_from_html(html_file):
    # Parse the HTML file
    with open(html_file, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f, 'lxml')

    # Extract data from HTML
    title_element = soup.find('h1', class_='p-name')
    if not title_element:
        print(f"Warning: No title found in {html_file}. Skipping.")
        return None
    title = title_element.text

    author_element = soup.find('a', class_='p-author')
    if not author_element:
        print(f"Warning: No author found in {html_file}. Skipping.")
        return None
    author = author_element.text

    pub_date_element = soup.find('time', class_='dt-published')
    if not pub_date_element or 'datetime' not in pub_date_element.attrs:
        print(f"Warning: No publication date found in {html_file}. Skipping.")
        return None
    pub_date_str = pub_date_element['datetime']
    
    canonical_link_element = soup.find('a', class_='p-canonical')
    if not canonical_link_element or 'href' not in canonical_link_element.attrs:
        print(f"Warning: No canonical link found in {html_file}. Skipping.")
        return None
    canonical_link = canonical_link_element['href']

    content_body = soup.find('section', {'data-field': 'body'})
    if not content_body:
        print(f"Warning: No content body found in {html_file}. Skipping.")
        return None

    # Format date to RFC 822 format
    pub_date = datetime.fromisoformat(pub_date_str.replace('Z', '+00:00')).strftime('%a, %d %b %Y %H:%M:%S GMT')
    guid = canonical_link.split('/')[-1]

    # Process images
    for img in content_body.find_all('img'):
        if 'src' in img.attrs:
            img['src'] = img['src'].replace('/max/1200/', '/max/1024/')
            img['alt'] = '' # Add alt attribute as in the example rss
    
    # Process figure captions
    for figcaption in content_body.find_all('figcaption'):
        figcaption.name = 'p'

    content_html = ''.join(str(tag) for tag in content_body.contents)

    # Create a new item
    item = ET.Element('item')

    item_title = ET.SubElement(item, 'title')
    item_title.text = title

    item_link = ET.SubElement(item, 'link')
    item_link.text = canonical_link + '?source=rss----b6fe347598df---4' # Mimic the link format

    item_guid = ET.SubElement(item, 'guid', isPermaLink='false')
    item_guid.text = 'https://medium.com/p/' + guid

    # Assuming a single category for now
    item_category = ET.SubElement(item, 'category')
    item_category.text = 'bitcoin-analysis'

    dc_creator = ET.SubElement(item, '{http://purl.org/dc/elements/1.1/}creator')
    dc_creator.text = author

    item_pub_date = ET.SubElement(item, 'pubDate')
    item_pub_date.text = pub_date
    
    atom_updated = ET.SubElement(item, '{http://www.w3.org/2005/Atom}updated')
    atom_updated.text = pub_date_str

    content_encoded = ET.SubElement(item, '{http://purl.org/rss/1.0/modules/content/}encoded')
    content_encoded.text = content_html
    
    return item

if __name__ == '__main__':
    html_dir = 'your-medium-html-file-dir'
    rss_template_file = 'rss.xml'
    output_file = 'final-output.xml'

    # Parse the template RSS file
    tree = ET.parse(rss_template_file)
    root = tree.getroot()
    channel = root.find('channel')

    # Remove existing items from the template
    for item in channel.findall('item'):
        channel.remove(item)

    for filename in os.listdir(html_dir):
        if filename.endswith('.html'):
            html_file_path = os.path.join(html_dir, filename)
            try:
                new_item = create_item_from_html(html_file_path)
                if new_item is not None:
                    channel.append(new_item)
                    print(f"Processed {filename}")
            except Exception as e:
                print(f"Error processing {filename}: {e}")

    # Register namespaces to avoid ns0, ns1 prefixes
    ET.register_namespace('dc', "http://purl.org/dc/elements/1.1/")
    ET.register_namespace('content', "http://purl.org/rss/1.0/modules/content/")
    ET.register_namespace('atom', "http://www.w3.org/2005/Atom")
    ET.register_namespace('cc', "http://cyber.law.harvard.edu/rss/creativeCommonsRssModule.html")

    # Write to output file
    tree.write(output_file, encoding='utf-8', xml_declaration=True)
    print(f"Combined RSS feed generated and saved to {output_file}")
