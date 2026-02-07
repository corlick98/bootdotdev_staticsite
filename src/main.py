import os, shutil, re
from markdown_blocks import markdown_to_html_node

def main():
    build_public("./static/", "./public/")
    generate_page("./content/index.md", "./template.html", "./public/index.html")


def build_public(src, dest):
    if os.path.exists(dest):
        shutil.rmtree(dest)
    if os.path.exists(src):
        copy_static(src, dest)

def copy_static(src, dest):
    if not os.path.exists(dest):
        os.mkdir(dest)
    for f in os.listdir(src):
        if os.path.isfile(src+f):
            shutil.copy(src+f, dest+f)
        elif os.path.isdir(src+f):
            copy_static(src+f+"/", dest+f+"/")

def extract_title(markdown):
    title = None
    for line in markdown.split("\n"):
        if line[:2] == "# ":
            title = line[2:]
    if line is None:
        raise Exception("No title found")
    return title

def generate_page(src_path, template_path, dest_path):
    md = ""
    with open(src_path) as f:
        md = f.read()
    template = ""
    with open(template_path) as f:
        template = f.read()
    html = markdown_to_html_node(md).to_html()
    title = extract_title(md)
    template = template.replace(r"{{ Title }}", title)
    template = template.replace(r"{{ Content }}", html)
    with open(dest_path, "w") as f:
        f.write(template)
    
            

main()