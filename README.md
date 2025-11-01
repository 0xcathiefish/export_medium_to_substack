# Medium HTML to RSS Converter for Substack Import

## Purpose

This tool is designed to solve the limitations encountered when importing Medium articles into Substack. The official RSS feed provided by Medium typically includes only the 10 most recent articles, which is insufficient for users who need to migrate a large number of historical posts. Since Substack's import mechanism relies primarily on RSS feed links and does not support direct HTML file imports, this solution was developed.

## Solution Overview

The core idea of this solution is as follows:

1.  **Download Your Data from Medium**: This includes all your articles as individual HTML files.
2.  **Convert HTML to RSS**: Use this tool to parse the downloaded HTML files and convert them into a compliant RSS XML format.
3.  **Host the RSS File**: Host the generated RSS XML file yourself (for example, by uploading it to Cloudflare R2 Storage).
4.  **Import to Substack**: Provide the link to your hosted RSS file to Substack. Substack will then fetch and import all your articles from this file.

This method allows you to bypass Medium's RSS limitations and successfully import all your historical articles into Substack.

## How to Use

### 1. Prerequisites

You will need Python 3 and the following libraries installed:

*   `beautifulsoup4`: For parsing HTML files.
*   `lxml`: A fast XML processing library used as a parser by BeautifulSoup.

### 2. Environment Setup and Dependency Installation

It is recommended to use a Python virtual environment to manage dependencies:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Script File

The core script for this tool is `html_to_rss.py`.

And you need to prefix your personal html dir and output file name

```
html_dir = 'your-medium-html-file-dir'
rss_template_file = 'rss.xml'
output_file = 'final-output.xml'
```

### 4. Preparing Input Files

*   **HTML Article Files**: Place all the article HTML files you downloaded from Medium into a specified directory (e.g., `/home/medium/posts`).
*   **RSS Template File**: Provide an `rss.xml` file to be used as a template for the RSS feed. This file should contain the basic structure of the `<channel>` and its namespace definitions.


**Please note: Since the future update may happen, this example file may not work. It is easy to generate your new example file by visiting your own Medium RSS feed through the official link which you can find in [medium help centre](https://help.medium.com/hc/en-us/articles/214874118-Using-RSS-feeds-of-profiles-publications-and-topics).**

### 5. Running the Script

In the directory where `html_to_rss.py` is located, execute the following command:

```bash
python3 html_to_rss.py
```

The script will perform the following actions:

*   Read the `rss.xml` template.
*   Iterate through all `.html` files in the specified directory (`/your-medium-html-file-dir`).
*   Parse each HTML file to extract the article's title, author, publication date, link, and content.
*   Format the extracted information into an RSS `<item>` element and append it to the `<channel>` of the RSS template.
*   Finally, generate a file named `final-output.xml` containing all the processed articles.

A successfule result
```
(venv) $ python3 html_to_rss.py 
Processed xxx-yyy.html
Processed xxx-yyy.html
Processed xxx-yyy.html
Processed xxx-yyy.html
Combined RSS feed generated and saved to summary_combined_rss.xml
```

### 6. Hosting and Importing to Substack

1.  Upload the generated `final-output.xml` file to a hosting service of your choice (e.g., Cloudflare R2 Storage).
2.  Obtain the public access link for this file.
3.  In Substack's import interface, provide the link to your `final-output.xml` file. Substack will then fetch and import all your articles.

## Notes

*   Please ensure that the structure of your HTML files is consistent with the standard format exported by Medium for the script to parse them correctly.
*   The script will skip any HTML files that cannot be parsed correctly and will print a warning message.
