import build_album

import os
from bs4 import BeautifulSoup as bs

def get_album_paths(albums_dir):
    """Get list of album paths"""
    albums = os.listdir(albums_dir)
    album_paths = []
    for album in albums:
        album_paths.append(os.path.join(albums_dir,album))
    return album_paths

def build_all_albums(album_paths):
    for path in album_paths:
        os.chdir(path)
        build_album.build_album()


if __name__ == "__main__":
    #print(get_album_paths("E:\\heeimweired.github.io\\Albums"))
    build_all_albums(get_album_paths("E:\\heeimweired.github.io\\Albums"))
