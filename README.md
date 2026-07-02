# YouTube Video Downloader (yt-dlp)

A script to download YouTube videos from a list of links in the `listyt.txt` file using the [yt-dlp](https://github.com/yt-dlp/yt-dlp) library.

---

## 📂 Directory Structure

```
downloadYT/
├── download/
│   ├── downloader.py   # Video download script
│   ├── listyt.txt      # List of YouTube links
├── videos/             # Folder for downloaded videos
```

---

> 🪟 Dùng Windows 11 và muốn cài từ đầu? Xem [INSTALL-WINDOWS.md](INSTALL-WINDOWS.md).

## 🚀 Usage Guide

### 1. Install required library

```bash
pip install -U yt-dlp
```

### 2. Add YouTube links to `listyt.txt`

Each line is a link, for example:

```
https://www.youtube.com/watch?v=zZvyZVN-f04
https://www.youtube.com/watch?v=0ZyolQE2d_w
```

### 3. Run the download script

```bash
cd downloadYT/download
python3 downloader.py
```

---

## 🔄 Update yt-dlp

- **Check current version:**
  ```bash
  yt-dlp --version
  ```

- **Uninstall old version:**
  ```bash
  pip uninstall -y yt-dlp
  ```

- **Install the latest version from PyPI:**
  ```bash
  pip install -U yt-dlp
  ```

- **(Recommended 🚀) Install the latest dev version from GitHub:**
  ```bash
  pip install -U git+https://github.com/yt-dlp/yt-dlp.git
  ```

- **If using the binary (Linux/Mac/Windows):**
  ```bash
  yt-dlp -U
  ```

---