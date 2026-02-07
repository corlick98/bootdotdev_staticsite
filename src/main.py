import os, shutil, re, sys
from markdown_blocks import markdown_to_html_node

HOST_LOCALE = "./docs/"

def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    build_public("./static/", HOST_LOCALE)
    generate_pages_recursive("./content/", "./template.html", HOST_LOCALE, basepath)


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

def generate_page(src_path, template_path, dest_path, basepath):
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
    template = template.replace(r'href="/', f"href=\"{basepath}")
    template = template.replace(r'src="/', f"src=\"{basepath}")
    dest_path = dest_path[:-2]+"html"
    with open(dest_path, "w") as f:
        f.write(template)
    
def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    for f in os.listdir(dir_path_content):
        if os.path.isfile(dir_path_content+f):
            generate_page(dir_path_content+f, template_path, dest_dir_path+f, basepath)
        elif os.path.isdir(dir_path_content+f):
            generate_pages_recursive(dir_path_content+f+"/", template_path, dest_dir_path+f+"/", basepath)
            

main()