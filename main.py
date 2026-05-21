"""docsting"""
import os
from bs4 import BeautifulSoup as bs

def get_dir():
    """Get the cwd
    E:\\heeimweired.github.io\\Albums\\Birds
    """
    return os.getcwd()

def split_all(path):
    """splits all path elements"""

    return path.split("\\")

def make_html_filename(cwd):
    """convert cwd path to html filename Albums_Birds.html"""
    cwd_list = split_all(cwd)
    return "_".join(cwd_list[-2:])+".html"

def get_image_folder_names_list(cwd):
    """Get list of folder names"""
    image_folders_dir = cwd + "\\ImageFiles"
    walk = os.walk(image_folders_dir)
    folder_name_list = []
    for (_,dirs,_) in walk:
        folder_name_list.append(dirs)
    folder_name_list = list(filter(None, folder_name_list))
    return folder_name_list[0]

def assemble_html(folder_names):
    """assemble the html"""
    html_string =   """<!doctype html><html><head>
                   <link rel="stylesheet" href="styles_gallery.css"></head><body>
                   <div class="gallery">"""
    for name in folder_names:
        gisl = ["""<div class="gallery-item"><a target="_blank" href="ImageFiles/""",
                """/FullRes.jpg"><img src="ImageFiles/""",
                """/Thumbnail.jpg" alt=\"""",
                """\"></a><div class="desc">""",
                """</div></div>"""]

        gallery_item_string = name.join(gisl)
        html_string += gallery_item_string
        
    html_string += """</div></body></html>"""
    soup = bs(html_string, features="html.parser")
    html_out = soup.prettify()
    return html_out

def save_html(html, html_name, cwd):
    """Save the html"""
    with open((cwd+"\\"+html_name), "w", encoding="utf-8") as f:
        f.write(html)

if __name__ == "__main__":
    a = assemble_html(get_image_folder_names_list(get_dir()))
    save_html(a, make_html_filename(get_dir()), get_dir())
    #print(get_image_folder_names_list(get_dir()))
