import hashlib
import os
import platform
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


class FullscreenArbuzOS:
    def __init__(self, root):
        self.root = root
        self.root.title("Arbuz OS Pro - Ultimate Simulation 2026")
        
        # Полноэкранный режим. Выход на клавишу ESCAPE
        self.root.attributes("-fullscreen", True)
        self.root.configure(bg="#0a0a0a")
        self.root.bind("<Escape>", lambda e: self.root.destroy())
        
        # Инициализация состояний системы
        self.real_os = self.detect_real_system()
        self.selected_user = "Офлайн Аккаунт"
        self.user_avatar_path = None # Путь к кастомному фото
        self.is_system_locked = False
        
        # Виртуальная файловая система
        self.virtual_fs = {
            "Диск_C": {
                "Рабочий_стол": {
                    "Инструкция.txt": "Добро пожаловать в Arbuz OS 2026!\nСистема объединяет стабильность Win 10 и дизайн Win 11.\nФормат .arb теперь полностью поддерживается.",
                    "Бесплатные_Робуксы.rar": "[WinRAR Архив] Внутри лежит free_robux.arb"
                }
            }
        }
        
        # Запуск с экрана BIOS
        self.show_asus_bios()

    def detect_real_system(self):
        os_name = platform.system()
        if os_name == "Linux":
            if os.path.exists("/etc/linuxmint/info"): return "Linux Mint"
            return "Ubuntu Linux"
        elif os_name == "Windows":
            return f"Windows {platform.release()}"
        return "Host OS Engine"

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ==========================================
    # 1. ARBUZ-ASUS UEFI BIOS (Стиль 2026)
    # ==========================================
    def show_asus_bios(self):
        self.clear_window()
        
        # Главный фрейм под стиль игровых BIOS ASUS ROG/TUF
        bios_bg = "#0d1117"
        self.root.configure(bg=bios_bg)
        
        top_menu = tk.Frame(self.root, bg="#161b22", height=40)
        top_menu.pack(fill="x")
        tk.Label(top_menu, text="ARBUZ-ASUS UEFI BIOS UTILITY - EZ MODE (v26.04)", font=("Arial", 10, "bold"), fg="#ff3b3b", bg="#161b22").pack(side="left", padx=15)
        
        main_frame = tk.Frame(self.root, bg=bios_bg)
        main_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Левая панель: Инфо о железе
        info_box = tk.LabelFrame(main_frame, text=" Hardware Information ", fg="#00ccff", bg=bios_bg, font=("Arial", 11, "bold"), padx=15, pady=15)
        info_box.pack(side="left", fill="both", expand=True, padx=10)
        
        tk.Label(info_box, text="CPU: AMD Ryzen / Intel Core Sandbox Turbo", font=("Courier", 11), fg="white", bg=bios_bg).pack(anchor="w", pady=5)
        tk.Label(info_box, text=f"HOST SYSTEM: {self.real_os}", font=("Courier", 11), fg="#ffcc00", bg=bios_bg).pack(anchor="w", pady=5)
        tk.Label(info_box, text="VRAM: Virtual Layer Allocation OK", font=("Courier", 11), fg="white", bg=bios_bg).pack(anchor="w", pady=5)
        
        # Правая панель: Boot Priority (Приоритет загрузки)
        boot_box = tk.LabelFrame(main_frame, text=" Boot Priority Menu ", fg="#00ffcc", bg=bios_bg, font=("Arial", 11, "bold"), padx=15, pady=15)
        boot_box.pack(side="right", fill="both", expand=True, padx=10)
        
        tk.Label(boot_box, text="[Устройство 1]: Установщик Arbuz OS (Live USB)", font=("Courier", 11), fg="#00ffcc", bg=bios_bg).pack(anchor="w", pady=5)
        tk.Label(boot_box, text=f"[Устройство 2]: Нативный загрузчик {self.real_os}", font=("Courier", 11), fg="white", bg=bios_bg).pack(anchor="w", pady=5)
        
        # Кнопка продолжения загрузки
        bottom_bar = tk.Frame(self.root, bg="#161b22", height=60)
        bottom_bar.pack(fill="x", side="bottom")
        
        btn_boot = tk.Button(bottom_bar, text="F10: Сохранить и запустить установку", font=("Arial", 10, "bold"), 
                             bg="#ff3b3b", fg="white", activebackground="#cc2222", bd=0, padx=20, pady=10, 
                             command=self.show_win10_installer)
        btn_boot.pack(side="right", padx=20, pady=8)

    # ==========================================
    # 2. УСТАНОВЩИК СИСТЕМЫ (Стиль Windows 10)
    # ==========================================
    def show_win10_installer(self):
        self.clear_window()
        # Фирменный фиолетово-синий цвет установщика Windows 10
        win_bg = "#4a148c" 
        self.root.configure(bg=win_bg)
        
        inst_frame = tk.Frame(self.root, bg="#2d1454", width=550, height=400, bd=1, relief="solid")
        inst_frame.pack(expand=True)
        inst_frame.pack_propagate(False)
        
        # Шапка установщика
        top = tk.Frame(inst_frame, bg="#1a0833", height=30)
        top.pack(fill="x")
        tk.Label(top, text="Установка Arbuz OS Pro", font=("Arial", 9), fg="white", bg="#1a0833").pack(side="left", padx=10)
        
        body = tk.Frame(inst_frame, bg="#2d1454")
        body.pack(fill="both", expand=True, padx=30, pady=20)
        
        tk.Label(body, text="Программа установки Arbuz OS", font=("Arial", 16), fg="white", bg="#2d1454").pack(anchor="w", pady=10)
        self.lbl_inst_progress = tk.Label(body, text="Готовность к копированию файлов 100%. Нажмите 'Далее'.", font=("Arial", 10), fg="#ccc", bg="#2d1454")
        self.lbl_inst_progress.pack(anchor="w", pady=15)
        
        self.inst_pbar = ttk.Progressbar(body, length=480, mode="determinate")
        self.inst_pbar.pack(pady=10)
        
        # Кнопка Начать Установку
        self.btn_next_inst = tk.Button(inst_frame, text="Далее", font=("Arial", 10), bg="#4a148c", fg="white", 
                                       activebackground="#6a1b9a", bd=1, relief="groove", width=12, pady=5,
                                       command=self.start_installation_processing)
        self.btn_next_inst.pack(side="right", padx=30, pady=20)

    def start_installation_processing(self):
        self.btn_next_inst.config(state="disabled")
        
        def run_pbar():
            for i in range(101):
                time.sleep(0.03)
                self.inst_pbar['value'] = i
                if i == 20: self.lbl_inst_progress.config(text="Распаковка компонентов Arbuz Architecture...")
                if i == 60: self.lbl_inst_progress.config(text="Установка функций эмуляции WinRAR и Браузера...")
                if i == 90: self.lbl_inst_progress.config(text="Настройка конфигурации экрана блокировки...")
            
            # Переход к экрану выбора пользователя
            self.show_login_screen()
            
        threading.Thread(target=run_pbar).start()

    # ==========================================
    # 3. ЭКРАН ВХОДА (Офлайн / Аккаунт с фото)
    # ==========================================
    def show_login_screen(self):
        self.clear_window()
        # Фон экрана блокировки (Элементы обоев Windows 10)
        self.root.configure(bg="#0f2b46")
        
        login_container = tk.Frame(self.root, bg="#0f2b46")
        login_container.pack(expand=True)
        
        # Имитация круглой аватарки (в Tkinter делаем квадратный стилизованный бокс)
        self.avatar_box = tk.Canvas(login_container, width=120, height=120, bg="#008080", highlightthickness=0)
        self.avatar_box.pack(pady=10)
        
        # Отрисовка дефолтной арбузной аватарки на Canvas (Зеленый круг, красное ядро)
        self.draw_default_avatar()
        
        self.lbl_username = tk.Label(login_container, text=self.selected_user, font=("Arial", 18), fg="white", bg="#0f2b46")
        self.lbl_username.pack(pady=5)
        
        # Поле ввода пароля (как в Windows)
        pass_frame = tk.Frame(login_container, bg="#0f2b46")
        pass_frame.pack(pady=10)
        entry_pass = tk.Entry(pass_frame, font=("Arial", 12), show="*", width=22, bd=1)
        entry_pass.pack(side="left")
        
        btn_go = tk.Button(pass_frame, text="→", font=("Arial", 10, "bold"), bg="#1f4e79", fg="white", bd=0, padx=8, command=self.login_to_desktop)
        btn_go.pack(side="left", padx=5)
        
        # ПАНЕЛЬ ВЫБОРА ПОЛЬЗОВАТЕЛЕЙ (Левый нижний угол)
        user_selector = tk.Frame(self.root, bg="#0f2b46")
        user_selector.pack(side="bottom", anchor="w", padx=40, pady=40)
        
        btn_user1 = tk.Button(user_selector, text="🍉 Офлайн Аккаунт", font=("Arial", 10), bg="#1f4e79", fg="white", bd=0, padx=10, pady=5, command=self.switch_to_offline)
        btn_user1.pack(anchor="w", pady=4)
        
        btn_user2 = tk.Button(user_selector, text="👤 Аккаунт Arbuz (Своё фото)", font=("Arial", 10), bg="#1f4e79", fg="white", bd=0, padx=10, pady=5, command=self.switch_to_online)
        btn_user2.pack(anchor="w", pady=4)

    def draw_default_avatar(self):
        self.avatar_box.delete("all")
        # Рисуем корку арбуза
        self.avatar_box.create_oval(10, 10, 110, 110, fill="#0d5c1d", outline="")
        # Мякоть
        self.avatar_box.create_oval(20, 20, 100, 100, fill="#d62222", outline="")
        # Косточки
        self.avatar_box.create_oval(45, 50, 50, 57, fill="black")
        self.avatar_box.create_oval(70, 50, 75, 57, fill="black")
        self.avatar_box.create_oval(55, 75, 60, 82, fill="black")

    def draw_custom_avatar(self):
        self.avatar_box.delete("all")
        # Стилизованная бизнес-аватарка пользователя загрузившего фото
        self.avatar_box.create_oval(10, 10, 110, 110, fill="#0078d7", outline="")
        self.avatar_box.create_oval(40, 30, 80, 70, fill="white", outline="")
        self.avatar_box.create_arc(20, 80, 100, 140, start=0, extent=180, fill="white", outline="")

    def switch_to_offline(self):
        self.selected_user = "Офлайн Аккаунт"
        self.lbl_username.config(text=self.selected_user)
        self.draw_default_avatar()

    def switch_to_online(self):
        # Окно выбора файла имитирует загрузку фотки пользователя в профиль
        file_path = filedialog.askopenfilename(title="Выберите фото для аватарки Arbuz ID")
        if file_path:
            self.user_avatar_path = file_path
            self.selected_user = "Пользователь: " + os.path.basename(file_path)[:12]
            self.lbl_username.config(text=self.selected_user)
            self.draw_custom_avatar()
            messagebox.showinfo("Профиль", "Фотография профиля успешно загружена в Arbuz Account!")

    def login_to_desktop(self):
        # Имитация экрана «Добро пожаловать» Windows 10
        self.clear_window()
        self.root.configure(bg="#0f2b46")
        
        load_frame = tk.Frame(self.root, bg="#0f2b46")
        load_frame.pack(expand=True)
        
        tk.Label(load_frame, text="Добро пожаловать", font=("Arial", 22), fg="white", bg="#0f2b46").pack(pady=10)
        
        # Крутящийся прогресс-бар точек
        p_loop = ttk.Progressbar(load_frame, mode="indeterminate", length=200)
        p_loop.pack(pady=10)
        p_loop.start(10)
        
        self.root.after(2000, self.build_main_desktop)

    # ==========================================
    # 4. РАБОЧИЙ СТОЛ (Стиль Windows 11 / 10)
    # ==========================================
    def build_main_desktop(self):
        self.clear_window()
        # Современные обои: смесь синего акцента Win 11 и темной темы
        self.root.configure(bg="#1e2430") 
        
        if self.is_system_locked:
            self.render_winlock_ui()
            return

        # ЯРЛЫКИ НА РАБОЧЕМ СТОЛЕ (Сетка слева)
        shortcuts = tk.Frame(self.root, bg="#1e2430")
        shortcuts.pack(side="left", anchor="nw", padx=25, pady=25)
        
        apps_list = [
            ("🌐 Полосатый Браузер", self.open_browser_app),
            ("📂 Мой Компьютер (Диск C)", self.open_explorer_app),
            ("🛡️ Kaspersky Total Control", self.open_kaspersky_app),
        ]
        
        for name, func in apps_list:
            btn = tk.Button(shortcuts, text=name, font=("Arial", 10), bg="#2d3545", fg="white",
                            activebackground="#3d485c", activeforeground="white", bd=0, 
                            padx=15, pady=10, width=24, anchor="w", command=func)
            btn.pack(pady=6)

        # ТАСКБАР (Панель задач снизу — Центрирование элементов как в Windows 11)
        taskbar = tk.Frame(self.root, bg="#161a22", height=45)
        taskbar.pack(side="bottom", fill="x")
        taskbar.pack_propagate(False)
        
        # Контейнер для кнопок по центру панели задач
        center_icons = tk.Frame(taskbar, bg="#161a22")
        center_icons.pack(expand=True)
        
        btn_win = tk.Button(center_icons, text=" ⊞ ", font=("Arial", 14), bg="#161a22", fg="#00ccff", 
                            activebackground="#252d3d", bd=0, padx=12,
                            command=lambda: messagebox.showinfo("Меню Пуск", f"Arbuz OS Engine 2026\nАккаунт: {self.selected_user}"))
        btn_win.pack(side="left", fill="y")
        
        btn_exp_tb = tk.Button(center_icons, text="📂", font=("Arial", 11), bg="#161a22", fg="white", activebackground="#252d3d", bd=0, padx=12, command=self.open_explorer_app)
        btn_exp_tb.pack(side="left", fill="y")

        btn_br_tb = tk.Button(center_icons, text="🌐", font=("Arial", 11), bg="#161a22", fg="white", activebackground="#252d3d", bd=0, padx=12, command=self.open_browser_app)
        btn_br_tb.pack(side="left", fill="y")

        # Часы справа
        clock = tk.Label(taskbar, text="20:26 \n 20.05.2026", font=("Arial", 8), fg="white", bg="#161a22", justify="center")
        clock.pack(side="right", padx=15, fill="y")

    # ==========================================
    # 5. ОКОННЫЕ ПРИЛОЖЕНИЯ (ПОЛНОСТЬЮ ИСПРАВЛЕНЫ)
    # ==========================================
    def open_browser_app(self):
        win = tk.Toplevel(self.root)
        win.title("Полосатый Браузер")
        win.geometry("700x480")
        win.configure(bg="#202124")
        
        # Навигация
        nav = tk.Frame(win, bg="#2f3033", height=35)
        nav.pack(fill="x")
        tk.Label(nav, text="Поиск или URL:", fg="white", bg="#2f3033", font=("Arial", 9)).pack(side="left", padx=10)
        
        url_bar = tk.Entry(nav, bg="#202124", fg="white", bd=0, width=55)
        url_bar.pack(side="left", padx=5, pady=4)
        url_bar.insert(0, "http://arbuz-free-robux.net")
        
        # Веб-страница раздачи
        page = tk.Frame(win, bg="white")
        page.pack(fill="both", expand=True, padx=10, pady=10)
        
        tk.Label(page, text="🔥 ХАЛЯВНЫЕ РОБУКСЫ БЕЗ ПРОВЕРОК! 🔥", font=("Arial", 14, "bold"), fg="#e60023", bg="white").pack(pady=15)
        tk.Label(page, text="Вы выиграли 100,000 Robux. Нажмите кнопку ниже для скачивания софта генерации.", font=("Arial", 10), fg="black", bg="white").pack(pady=5)
        
        def download_exploit():
            self.virtual_fs["Диск_C"]["Рабочий_стол"]["free_robux.arb"] = "PAYLOAD_WINLOCKER_ACTIVATE"
            messagebox.showinfo("Загрузчик", "Файл 'free_robux.arb' успешно загружен на Ваш Рабочий Стол через Браузер!")
            win.destroy()
            self.build_main_desktop()

        tk.Button(page, text="СКАЧАТЬ ROBUX_GEN.ARB", font=("Arial", 11, "bold"), bg="#0084ff", fg="white", 
                  bd=0, padx=20, pady=10, command=download_exploit).pack(pady=25)

    def open_explorer_app(self):
        win = tk.Toplevel(self.root)
        win.title("Проводник Arbuz OS")
        win.geometry("600x400")
        win.configure(bg="#191919")
        
        path_lbl = tk.Label(win, text="Этот компьютер > Диск C > Рабочий стол", font=("Arial", 9), fg="#858585", bg="#191919")
        path_lbl.pack(anchor="w", padx=15, pady=8)
        
        area = tk.Frame(win, bg="#202020")
        area.pack(fill="both", expand=True, padx=15, pady=5)
        
        folder_content = self.virtual_fs["Диск_C"]["Рабочий_стол"]
        
        for name, data in list(folder_content.items()):
            row = tk.Frame(area, bg="#202020")
            row.pack(fill="x", pady=4, padx=5)
            
            icon = "📦" if name.endswith(".rar") else "⚡" if name.endswith(".arb") else "📄"
            tk.Label(row, text=f"{icon} {name}", font=("Arial", 10), fg="white", bg="#202020").pack(side="left", padx=5)
            
            # Логика назначения корректных триггеров клика
            if name.endswith(".rar"):
                cmd = lambda n=name: self.open_winrar_app(n, win)
            elif name.endswith(".arb"):
                cmd = lambda n=name, w=win: self.execute_arb_payload(n, w)
            else:
                cmd = lambda d=data: messagebox.showinfo("Просмотр документа", d)
                
            tk.Button(row, text="Открыть", font=("Arial", 9), bg="#2d2d2d", fg="white", bd=0, padx=10, pady=2, command=cmd).pack(side="right")

    def open_winrar_app(self, archive_name, parent_win):
        parent_win.destroy()
        win = tk.Toplevel(self.root)
        win.title(f"WinRAR - {archive_name}")
        win.geometry("450x250")
        win.configure(bg="#3c2415") # Классический коричневый интерфейс WinRAR
        
        tk.Label(win, text=f"Архивный менеджер: {archive_name}", font=("Arial", 10, "bold"), fg="white", bg="#3c2415").pack(pady=10)
        tk.Label(win, text="Содержимое пакета: \n  ↳ free_robux.arb", font=("Courier", 11), fg="#ffcc00", bg="#3c2415", justify="left").pack(pady=10)
        
        def unpack():
            self.virtual_fs["Диск_C"]["Рабочий_стол"]["free_robux.arb"] = "PAYLOAD"
            messagebox.showinfo("WinRAR Status", "Файл free_robux.arb успешно распакован на Рабочий Стол.")
            win.destroy()
            self.open_explorer_app()
            
        tk.Button(win, text="Извлечь в текущую папку", font=("Arial", 10), bg="#57351f", fg="white", bd=0, padx=12, pady=6, command=unpack).pack(pady=15)

    def open_kaspersky_app(self):
        win = tk.Toplevel(self.root)
        win.title("Kaspersky Total Control 2026")
        win.geometry("550x380")
        win.configure(bg="#0b1619")
        
        tk.Label(win, text="KASPERSKY CORE DEFENDER", font=("Arial", 12, "bold"), fg="#00ffcc", bg="#0b1619").pack(pady=15)
        
        self.lbl_av_info = tk.Label(win, text="Мониторинг активности запущен. Угроз в памяти нет.", font=("Arial", 10), fg="white", bg="#0b1619")
        self.lbl_av_info.pack(pady=20)
        
        def scan_process():
            self.lbl_av_info.config(text="Идет глубокое сканирование каталога Диск_C...", fg="#ffcc00")
            time.sleep(2.5)
            
            # Проверяем и лечим вирус блокировщика
            if "free_robux.arb" in self.virtual_fs["Диск_C"]["Рабочий_стол"]:
                del self.virtual_fs["Диск_C"]["Рабочий_стол"]["free_robux.arb"]
                self.is_system_locked = False
                self.lbl_av_info.config(text="УСПЕШНО ЛЕЧЕНО: Удален Trojan.Arbuz.Winlock!", fg="#00ff88")
                messagebox.showinfo("Kaspersky Clean", "Вредоносный скрипт ликвидирован. Блокировка ядра снята.")
            else:
                self.lbl_av_info.config(text="Сканирование завершено. Вирусов не найдено.", fg="#00ff88")
                
        tk.Button(win, text="Запустить сканирование системы", font=("Arial", 10), bg="#005d4f", fg="white", 
                  bd=0, padx=15, pady=8, command=lambda: threading.Thread(target=scan_process).start()).pack(pady=20)

    # ==========================================
    # 6. ТРИГГЕР ЗАПУСКА ВИРУСА И ВИНЛОКЕР
    # ==========================================
    def execute_arb_payload(self, file_name, parent_win):
        parent_win.destroy()
        # Запуск вредоносного .arb файла блокирует рабочий стол
        self.is_system_locked = True
        self.build_main_desktop()

    def render_winlock_ui(self):
        # Экран блокировки трояном (Красный экран смерти Windows-style)
        lock_screen = tk.Frame(self.root, bg="#7a0000")
        lock_screen.pack(fill="both", expand=True)
        
        tk.Label(lock_screen, text=" ArOs Winlock Security Alert System ", font=("Arial", 22, "bold"), fg="yellow", bg="#7a0000").pack(pady=100)
        tk.Label(lock_screen, text="Ядро Arbuz OS повреждено файлом бесплатного генератора робуксов.\nДля восстановления управления требуется запуск внешней утилиты Касперского.", 
                 font=("Arial", 12), fg="white", bg="#7a0000").pack(pady=20)
        
        # Легальный метод очистки вируса через Касперского из этого же экрана
        tk.Button(lock_screen, text="Запустить Kaspersky Rescue Scanner", font=("Arial", 11, "bold"), 
                  bg="black", fg="#00ffaa", bd=0, padx=25, pady=12, command=self.open_kaspersky_app).pack(pady=30)


if __name__ == "__main__":
    root = tk.Tk()
    app = FullscreenArbuzOS(root)
    root.mainloop()