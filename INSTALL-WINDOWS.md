# 🪟 Hướng dẫn cài đặt trên Windows 11 (cài mới từ đầu)

Hướng dẫn này dành cho máy Windows 11 **chưa cài gì cả** — sẽ cài lần lượt: Python, FFmpeg, tải project và chạy script tải video YouTube.

---

## 1. Cài đặt Python

1. Vào https://www.python.org/downloads/ và tải bản Python mới nhất (>= 3.9).
2. Chạy file cài đặt vừa tải.
3. ⚠️ **Quan trọng**: ở màn hình đầu tiên, tick chọn **"Add python.exe to PATH"** trước khi bấm **Install Now**.
4. Sau khi cài xong, mở **PowerShell** (bấm Start, gõ `PowerShell`, mở lên) và kiểm tra:
   ```powershell
   python --version
   pip --version
   ```
   Nếu hiện ra số phiên bản (ví dụ `Python 3.12.x`) là đã cài thành công.

---

## 2. Cài đặt FFmpeg

Script dùng FFmpeg để ghép video và audio lại thành file `.mp4`, nếu không có FFmpeg thì tải video có thể lỗi hoặc thiếu tiếng.

Cách đơn giản nhất là dùng **winget** (có sẵn trên Windows 11):

```powershell
winget install ffmpeg
```

Sau khi cài xong, **đóng và mở lại PowerShell**, rồi kiểm tra:

```powershell
ffmpeg -version
```

Nếu PowerShell báo không nhận lệnh `ffmpeg`, cài thủ công như sau:

1. Vào https://www.gyan.dev/ffmpeg/builds/ (bản build cho Windows), tải file **"ffmpeg-release-essentials.zip"**.
2. Giải nén vào một thư mục cố định, ví dụ: `C:\ffmpeg`.
3. Bên trong sẽ có thư mục `bin` chứa `ffmpeg.exe` (ví dụ: `C:\ffmpeg\bin`).
4. Thêm đường dẫn đó vào biến môi trường PATH:
   - Bấm Start, gõ **"Edit the system environment variables"** → mở lên.
   - Bấm **Environment Variables**.
   - Ở mục **System variables**, chọn dòng **Path** → **Edit** → **New** → dán `C:\ffmpeg\bin` → **OK** tất cả các cửa sổ.
5. Mở PowerShell mới và kiểm tra lại `ffmpeg -version`.

---

## 3. Cài đặt Git (tùy chọn, để tải project)

Nếu chưa có Git:

```powershell
winget install Git.Git
```

Nếu không muốn cài Git, có thể bỏ qua bước này và **tải project dưới dạng file ZIP** ở bước 4.

---

## 4. Tải project về máy

**Cách 1 — dùng Git:**

```powershell
git clone https://github.com/<tên-user>/YT-download.git
cd YT-download
```

**Cách 2 — không cần Git:**

1. Vào trang GitHub của project → bấm nút **Code** → **Download ZIP**.
2. Giải nén file ZIP ra một thư mục, ví dụ: `C:\Users\<Tên bạn>\YT-download`.
3. Mở PowerShell rồi di chuyển vào thư mục đó:
   ```powershell
   cd C:\Users\<Tên bạn>\YT-download
   ```

---

## 5. Tạo môi trường ảo (khuyến nghị)

Giúp thư viện Python của project không ảnh hưởng tới các project khác trên máy.

```powershell
python -m venv venv
venv\Scripts\activate
```

Sau khi chạy `activate`, đầu dòng lệnh PowerShell sẽ hiện `(venv)`. Từ giờ mỗi lần mở PowerShell mới để chạy script, nhớ chạy lại lệnh `venv\Scripts\activate` (đứng trong thư mục project).

> Nếu PowerShell báo lỗi **"running scripts is disabled on this system"**, chạy lệnh sau một lần rồi thử lại:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

---

## 6. Cài đặt yt-dlp

```powershell
pip install -r requirements.txt
```

Hoặc cài trực tiếp:

```powershell
pip install -U yt-dlp
```

Kiểm tra:

```powershell
yt-dlp --version
```

---

## 7. Thêm link video cần tải

Mở file `download\listyt.txt` bằng Notepad (hoặc bất kỳ trình soạn thảo nào), mỗi dòng là 1 link YouTube:

```
https://www.youtube.com/watch?v=zZvyZVN-f04
https://www.youtube.com/watch?v=0ZyolQE2d_w
```

---

## 8. Chạy script tải video

```powershell
cd download
python downloader.py
```

Video tải về sẽ nằm trong thư mục `videos\` (tự động tạo, nằm ngang hàng với thư mục `download\`).

---

## 9. Cập nhật yt-dlp sau này

YouTube hay thay đổi nên thỉnh thoảng cần cập nhật `yt-dlp` lên bản mới nhất:

```powershell
pip uninstall -y yt-dlp
pip install -U yt-dlp
```

Hoặc bản mới nhất trực tiếp từ GitHub (thường sửa lỗi nhanh hơn bản PyPI):

```powershell
pip install -U git+https://github.com/yt-dlp/yt-dlp.git
```

(Trên Windows cần cài Git ở bước 3 thì lệnh này mới chạy được.)

---

## 🛠️ Xử lý lỗi thường gặp

| Lỗi | Nguyên nhân | Cách sửa |
|---|---|---|
| `'python' is not recognized...` | Chưa tick "Add to PATH" khi cài Python | Cài lại Python, nhớ tick ô đó, hoặc thêm thủ công vào PATH |
| `'pip' is not recognized...` | Giống lỗi trên | Chạy `python -m pip --version` thay cho `pip` |
| `'ffmpeg' is not recognized...` | Chưa cài FFmpeg hoặc chưa thêm vào PATH | Xem lại bước 2 |
| Video tải xong không ghép được audio/video | Thiếu FFmpeg | Cài FFmpeg như bước 2 |
| `ERROR: Unable to extract...` khi tải | yt-dlp cũ, YouTube đổi cấu trúc | Cập nhật yt-dlp theo bước 9 |
| PowerShell chặn script `venv\Scripts\activate.ps1` | Chính sách Execution Policy | Chạy `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
