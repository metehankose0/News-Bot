import feedparser
import webbrowser
from tkinter import *
from tkinter import ttk

# Temel pencere ayarları
window = Tk()
window.title("Haber Bot Programı")
window.geometry("1080x600")
window.configure(bg="#f0f2f5") # Açık gri arka plan

# --- Modern Stil ve Renk Tanımları ---
font_title = ("Segoe UI", 16, "bold")
font_btn = ("Segoe UI", 13, "bold")
font_news_title = ("Segoe UI", 12, "bold")
font_news_link = ("Segoe UI", 10, "underline")

color_menu_bg = "#2c3e50"
color_menu_btn = "#34495e"
color_menu_btn_active = "#3498db"
color_menu_text = "#ffffff"

color_news_bg = "#ffffff"
color_text_dark = "#1c1e21"
color_link = "#0056b3"

# --- Fonksiyonlar ---

def open_url(event):
    # Linki webview yerine varsayılan tarayıcıda açıyoruz
    # (Tkinter'ın donmasını engeller ve daha akıcıdır)
    url = event.widget.cget("text")
    webbrowser.open_new(url)

def default_color_button():
    btn_son_dakika.configure(bg=color_menu_btn)
    btn_dunya.configure(bg=color_menu_btn)
    btn_ekonomi.configure(bg=color_menu_btn)
    btn_saglik.configure(bg=color_menu_btn)

def clear_frame():
    for widget in scrollable_frame.winfo_children():
        widget.destroy()

def add_haberler(haberler, kaynak_ismi):
    # Kaynak başlığı ekleme (Örn: CNN Türk, Ensonhaber)
    lbl_kaynak = Label(scrollable_frame, text=f"📍 {kaynak_ismi}", font=font_title, bg=color_news_bg, fg="#e74c3c", anchor="w", pady=10)
    lbl_kaynak.pack(side=TOP, fill="x", padx=10, pady=(10, 0))

    haber_count = 0
    for haber in haberler.entries:
        if haber_count >= 5:
            break
        
        # Her haber için bir şerit (Card) oluşturuyoruz
        haber_frame = Frame(scrollable_frame, bg=color_news_bg)
        haber_frame.pack(side=TOP, fill="x", padx=15, pady=5)
        
        # Haber Başlığı
        Label(haber_frame, text=f"• {haber.title}", anchor='w', font=font_news_title, bg=color_news_bg, fg=color_text_dark, wraplength=750, justify="left").pack(side=TOP, fill='x')
        
        # Haber Linki
        lbl_link = Label(haber_frame, text=haber.link, anchor='w', font=font_news_link, fg=color_link, bg=color_news_bg, cursor="hand2")
        lbl_link.pack(side=TOP, fill="x", padx=15)
        lbl_link.bind("<Button-1>", open_url)
        
        # Ayırıcı ince çizgi
        Frame(scrollable_frame, bg="#e1E8ed", height=1).pack(side=TOP, fill="x", padx=10, pady=5)
        
        haber_count += 1

def fetch_news(urls, source_names):
    clear_frame()
    # Arayüzü güncelle (buton renk değişiminin hemen yansıması için)
    window.update()
    
    for url, isim in zip(urls, source_names):
        haberler = feedparser.parse(url)
        add_haberler(haberler, isim)

# --- Haber URL Listeleri ---

son_dakika_url = [
    "https://www.ensonhaber.com/rss/ensonhaber.xml",
    "https://www.cnnturk.com/feed/rss/all/news"
]
dunya_url = [ 
    "https://www.ensonhaber.com/rss/dunya.xml",
    "https://www.cnnturk.com/feed/rss/dunya/news"
]
ekonomi_url = [
    "https://www.ensonhaber.com/rss/ekonomi.xml",
    "https://www.cnnturk.com/feed/rss/ekonomi/news"
]
saglik_url = [
    "https://www.ensonhaber.com/rss/saglik.xml",
    "https://www.cnnturk.com/feed/rss/saglik/news"
]
kaynak_isimleri = ["Ensonhaber", "CNN Türk"]

def son_dakika_command():
    default_color_button()
    btn_son_dakika.configure(bg=color_menu_btn_active)
    fetch_news(son_dakika_url, kaynak_isimleri)

def dunya_command():
    default_color_button()
    btn_dunya.configure(bg=color_menu_btn_active)
    fetch_news(dunya_url, kaynak_isimleri)

def ekonomi_command():
    default_color_button()
    btn_ekonomi.configure(bg=color_menu_btn_active)
    fetch_news(ekonomi_url, kaynak_isimleri)

def saglik_command():
    default_color_button()
    btn_saglik.configure(bg=color_menu_btn_active)
    fetch_news(saglik_url, kaynak_isimleri)

# --- Arayüz Yerleşimi (Layout) ---

# Sol Taraf: Menü Çerçevesi
fr_buttons = Frame(window, bg=color_menu_bg, width=220)
fr_buttons.pack(side=LEFT, fill="y")
fr_buttons.pack_propagate(False) # Sabit genişlik için

# Uygulama Başlığı
Label(fr_buttons, text="📰 HABER BOT", font=("Segoe UI", 18, "bold"), bg=color_menu_bg, fg=color_menu_text, pady=20).pack(fill="x")

# Menü Butonları
btn_kws = {
    "font": font_btn, 
    "bg": color_menu_btn, 
    "fg": color_menu_text, 
    "activebackground": color_menu_btn_active, 
    "activeforeground": "white", 
    "bd": 0, 
    "pady": 15, 
    "cursor": "hand2"
}

btn_son_dakika = Button(fr_buttons, text="🔥 Son Dakika", command=son_dakika_command, **btn_kws)
btn_son_dakika.pack(fill="x", pady=2)

btn_dunya = Button(fr_buttons, text="🌍 Dünya", command=dunya_command, **btn_kws)
btn_dunya.pack(fill="x", pady=2)

btn_ekonomi = Button(fr_buttons, text="💰 Ekonomi", command=ekonomi_command, **btn_kws)
btn_ekonomi.pack(fill="x", pady=2)

btn_saglik = Button(fr_buttons, text="⚕️ Sağlık", command=saglik_command, **btn_kws)
btn_saglik.pack(fill="x", pady=2)

# Sağ Taraf: Ana Haber Ekranı
fr_main = Frame(window, bg="#f0f2f5")
fr_main.pack(side=RIGHT, fill="both", expand=True)

# Scrollbar (Kaydırma Çubuğu) Ayarları
canvas = Canvas(fr_main, bg=color_news_bg, highlightthickness=0)
scrollbar = ttk.Scrollbar(fr_main, orient="vertical", command=canvas.yview)
scrollable_frame = Frame(canvas, bg=color_news_bg)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

# Fare tekerleği ile kaydırma desteği
def _on_mousewheel(event):
    # Windows'ta tekerlek kaydırma hassasiyeti
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

# Frame'i Canvas içine yerleştiriyoruz
frame_id = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

# Canvas boyutu değiştiğinde içindeki frame'in genişliğini ayarlama
def configure_frame_width(event):
    canvas.itemconfig(frame_id, width=event.width)

canvas.bind("<Configure>", configure_frame_width)

canvas.pack(side="left", fill="both", expand=True, padx=20, pady=20)
scrollbar.pack(side="right", fill="y", pady=20)

# Uygulama açıldığında ilk başta "Son Dakika" seçili gelsin
son_dakika_command()

window.mainloop()
