import os, shutil

def main():
    build_public("./static/", "./public/")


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
            

main()