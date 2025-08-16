import os
import urllib.parse
import yt_dlp

# Directory and file paths
DOWNLOAD_DIR = "../videos"
LIST_FILE = "./listyt.txt"

# Create download directory if it doesn't exist
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)


def clean_url(url: str) -> str:
    """
    Clean YouTube URL: remove t=, list= parameters to download single video only.
    """
    parsed = urllib.parse.urlparse(url)
    query = urllib.parse.parse_qs(parsed.query)

    for key in ["t", "list", "index", "pp"]:
        if key in query:
            query.pop(key)

    clean_query = urllib.parse.urlencode(query, doseq=True)
    clean = urllib.parse.urlunparse(parsed._replace(query=clean_query))
    return clean


def progress_hook(d):
    """
    Progress hook for displaying download progress.
    """
    if d["status"] == "downloading":
        percent = d.get("_percent_str", "").strip()
        speed = d.get("_speed_str", "").strip()
        eta = d.get("eta", 0)
        print(f"\rDownloading... {percent} | {speed} | ETA: {eta}s", end="", flush=True)
    elif d["status"] == "finished":
        print("\nDone, processing file...")


def download_video(url: str, output_path: str):
    """
    Download YouTube video using yt-dlp (skip if file already exists).
    """
    try:
        # First, get metadata to know the expected filename
        info_opts = {"quiet": True, "skip_download": True}
        with yt_dlp.YoutubeDL(info_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            title = info.get("title", "unknown")
            ext = info.get("ext", "mp4")
            filename = f"{title}.{ext}"
            filepath = os.path.join(output_path, filename)

        # Skip if file already exists
        if os.path.exists(filepath):
            print(f"\n⏭ Skipped: {filename} (already exists)\n")
            return

        # Download if not exists
        ydl_opts = {
            "format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "outtmpl": os.path.join(output_path, "%(title)s.%(ext)s"),
            "merge_output_format": "mp4",
            "progress_hooks": [progress_hook],
            "quiet": True,
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\nStarting download: {title}")
            ydl.download([url])
            print(f"✅ Finished downloading: {title}\n")

    except Exception as e:
        print(f"⚠️ Error downloading {url}: {str(e)}")


def main():
    try:
        with open(LIST_FILE, "r", encoding="utf-8") as file:
            urls = file.readlines()

        for url in urls:
            url = url.strip()
            if url:
                clean = clean_url(url)
                download_video(clean, DOWNLOAD_DIR)

    except FileNotFoundError:
        print(f"❌ File not found: {LIST_FILE}")
    except Exception as e:
        print(f"⚠️ Error reading file: {str(e)}")


if __name__ == "__main__":
    main()