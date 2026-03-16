#!/usr/bin/env python3
"""Minimal grep with recursive search and file type filtering."""
import os,re,argparse
def search(pattern,paths,recursive=False,ext=None,ignore_case=False):
    flags=re.IGNORECASE if ignore_case else 0; pat=re.compile(pattern,flags)
    for path in paths:
        if os.path.isdir(path) and recursive:
            for root,_,files in os.walk(path):
                for f in files:
                    if ext and not f.endswith(ext): continue
                    fp=os.path.join(root,f); search_file(pat,fp)
        else: search_file(pat,path)
def search_file(pat,fp):
    try:
        for i,line in enumerate(open(fp),1):
            if pat.search(line): print(f"{fp}:{i}: {line.rstrip()}")
    except (UnicodeDecodeError,PermissionError): pass
def main():
    p=argparse.ArgumentParser(); p.add_argument("pattern"); p.add_argument("paths",nargs="+")
    p.add_argument("-r","--recursive",action="store_true"); p.add_argument("-i","--ignore-case",action="store_true")
    p.add_argument("--ext",help="File extension filter")
    a=p.parse_args(); search(a.pattern,a.paths,a.recursive,a.ext,a.ignore_case)
if __name__=="__main__": main()
