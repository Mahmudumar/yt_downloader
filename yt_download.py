import yt_dlp

while True:
    # url = "https://youtu.be/L5rezYPn0Z4?feature=shared"
    url = input("Enter the URL of the yt vid")

    if "stop()" in url:
        break

    ydl_opts = {'outtmpl': '%(title)s.%(ext)s'}

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info_dict = ydl.extract_info(url, download=True)
        title = info_dict.get('title', None) # pyright: ignore[reportOptionalMemberAccess]
        author = info_dict.get('uploader', None) # pyright: ignore[reportOptionalMemberAccess]
        print(f'Title: {title}, Author: {author}')

print("Bye")
