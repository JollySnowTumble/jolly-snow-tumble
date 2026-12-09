# Jolly Snow Tumble — trang 1 game (kiểu crosswordle.vercel.app)

- `index.html` (tiếng Tây Ban Nha) và `en/index.html` (tiếng Anh): trang tĩnh, tự chứa CSS/JS.
- Game nhúng từ `https://jajagaming.com/games/jolly-snow-tumble/index.html?lang=es|en`.
- Header kiểu Crosswordle: ? (Cómo jugar – 4 bước, tự mở lần đầu), biểu đồ (9 niveles), chia sẻ, ajustes.
- SEO: canonical, hreflang es/en, Open Graph, JSON-LD VideoGame (sameAs → trang game trên jajagaming.com), sitemap.xml, robots.txt.
- `build.py`: sửa nội dung rồi chạy `python3 build.py` để sinh lại các trang. Nếu tên miền Vercel khác, sửa biến `SITE`.

## Đưa lên Vercel
1. Tạo repo GitHub (vd. `jolly-snow-tumble`), upload toàn bộ thư mục này.
2. Vercel → Add New → Project → Import repo → Framework Preset: **Other**, Build Command để trống, Output Directory: `.` → Deploy.
3. Đặt tên project là `jolly-snow-tumble` để có https://jolly-snow-tumble.vercel.app (nếu tên đã bị dùng, Vercel sẽ thêm hậu tố → sửa `SITE` trong build.py, chạy lại, push lại).
   Cách nhanh không cần GitHub: cài Vercel CLI, đứng trong thư mục và chạy `vercel --prod`.
4. Khai báo trong Google Search Console, nộp `sitemap.xml`.
