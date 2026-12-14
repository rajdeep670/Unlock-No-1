import subprocess
import threading
import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class UnlockNo1App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Unlock No 1 - All Android Utility v1.1")
        self.geometry("900x560")
        self.resizable(False, False)

        self.active_process = None

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- বাম পাশের সাইডবার ---
        self.sidebar = ctk.CTkFrame(self, width=190, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        ctk.CTkLabel(
            self.sidebar, text="UNLOCK NO 1", font=ctk.CTkFont(size=22, weight="bold")
        ).pack(pady=(25, 2))
        ctk.CTkLabel(
            self.sidebar, text="v1.1 | Android Suite", text_color="gray", font=ctk.CTkFont(size=12)
        ).pack(pady=(0, 25))

        self.nav_buttons = {}
        tabs = [
            ("adb", "ADB & Info"),
            ("fastboot", "Fastboot Mode"),
            ("mtk", "MediaTek (MTK)"),
        ]
        for key, label in tabs:
            btn = ctk.CTkButton(
                self.sidebar,
                text=label,
                height=38,
                anchor="w",
                fg_color="transparent",
                hover_color="#1f538d",
                command=lambda k=key: self.switch_tab(k),
            )
            btn.pack(fill="x", padx=15, pady=5)
            self.nav_buttons[key] = btn

        # প্রসেস স্টপ বাটন
        ctk.CTkButton(
            self.sidebar,
            text="Stop Process",
            fg_color="#b71c1c",
            hover_color="#7f0000",
            command=self.stop_process,
        ).pack(side="bottom", fill="x", padx=15, pady=20)

        # --- ডান পাশের মেইন এরিয়া ---
        self.right_frame = ctk.CTkFrame(self, corner_radius=10)
        self.right_frame.grid(row=0, column=1, sticky="nsew", padx=15, pady=15)
        self.right_frame.grid_rowconfigure(1, weight=1)
        self.right_frame.grid_columnconfigure(0, weight=1)

        # ট্যাব কন্টেইনার (উপরের অংশ)
        self.tab_container = ctk.CTkFrame(self.right_frame, fg_color="transparent")
        self.tab_container.grid(row=0, column=0, sticky="ew", padx=15, pady=(15, 5))

        # ট্যাব ফ্রেমগুলো তৈরি
        self.frames = {
            "adb": self.build_adb_tab(),
            "fastboot": self.build_fastboot_tab(),
            "mtk": self.build_mtk_tab(),
        }

        # --- লাইভ কনসোল লগ বক্স (নিচের অংশ) ---
        self.log_box = ctk.CTkTextbox(self.right_frame, font=("Consolas", 13))
        self.log_box.grid(row=1, column=0, sticky="nsew", padx=15, pady=(10, 15))

        self.switch_tab("adb")
        self.log("Unlock No 1 v1.1 Ready. যেকোনো ট্যাব সিলেক্ট করে কাজ শুরু করুন।")

    # ================= ট্যাব বিল্ডার্স =================
    def build_adb_tab(self):
        frame = ctk.CTkFrame(self.tab_container, fg_color="transparent")
        ctk.CTkLabel(frame, text="ADB Device Management", font=ctk.CTkFont(size=18, weight="bold")).pack(anchor="w", pady=(0, 10))

        grid = ctk.CTkFrame(frame, fg_color="transparent")
        grid.pack(fill="x")

        ctk.CTkButton(grid, text="Read Device Info", command=self.read_adb_info).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkButton(grid, text="Reboot Recovery", command=lambda: self.run_cmd(["tools/adb.exe", "reboot", "recovery"])).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkButton(grid, text="Reboot Fastboot", command=lambda: self.run_cmd(["tools/adb.exe", "reboot", "bootloader"])).grid(row=0, column=2, padx=5, pady=5)
        ctk.CTkButton(grid, text="Normal Reboot", fg_color="#2e7d32", hover_color="#1b5e20", command=lambda: self.run_cmd(["tools/adb.exe", "reboot"])).grid(row=0, column=3, padx=5, pady=5)
        return frame

    def build_fastboot_tab(self):
        frame = ctk.CTkFrame(self.tab_container, fg_color="transparent")
        ctk.CTkLabel(frame, text="Fastboot Utilities", font=ctk.CTkFont(size=18, weight="bold")).pack(anchor="w", pady=(0, 10))

        grid = ctk.CTkFrame(frame, fg_color="transparent")
        grid.pack(fill="x")

        ctk.CTkButton(grid, text="Check Device", command=lambda: self.run_cmd(["tools/fastboot.exe", "devices"])).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkButton(grid, text="Read Fastboot Info", command=lambda: self.run_cmd(["tools/fastboot.exe", "getvar", "all"])).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkButton(grid, text="Unlock Bootloader", fg_color="#d84315", hover_color="#bf360c", command=lambda: self.run_cmd(["tools/fastboot.exe", "flashing", "unlock"])).grid(row=0, column=2, padx=5, pady=5)
        ctk.CTkButton(grid, text="Factory Reset (-w)", fg_color="#c62828", hover_color="#8e0000", command=lambda: self.run_cmd(["tools/fastboot.exe", "-w"])).grid(row=1, column=0, padx=5, pady=5)
        ctk.CTkButton(grid, text="Reboot System", fg_color="#2e7d32", hover_color="#1b5e20", command=lambda: self.run_cmd(["tools/fastboot.exe", "reboot"])).grid(row=1, column=1, padx=5, pady=5)
        return frame

    def build_mtk_tab(self):
        frame = ctk.CTkFrame(self.tab_container, fg_color="transparent")
        ctk.CTkLabel(frame, text="MediaTek (MTKClient) BROM / Preloader", font=ctk.CTkFont(size=18, weight="bold")).pack(anchor="w", pady=(0, 4))
        ctk.CTkLabel(frame, text="টিপস: বাটনে ক্লিক করে ফোন বন্ধ অবস্থায় Vol+ ও Vol- চেপে USB কানেক্ট করুন।", text_color="#ffca28", font=ctk.CTkFont(size=12)).pack(anchor="w", pady=(0, 10))

        grid = ctk.CTkFrame(frame, fg_color="transparent")
        grid.pack(fill="x")

        ctk.CTkButton(grid, text="Read Partition Table", command=lambda: self.run_cmd(["mtk", "printgpt"])).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkButton(grid, text="Format Data (Factory Reset)", fg_color="#c62828", hover_color="#8e0000", command=lambda: self.run_cmd(["mtk", "e", "metadata,userdata,md_udc"])).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkButton(grid, text="Reset FRP", fg_color="#ef6c00", hover_color="#e65100", command=lambda: self.run_cmd(["mtk", "e", "frp"])).grid(row=0, column=2, padx=5, pady=5)
        ctk.CTkButton(grid, text="Unlock Bootloader", fg_color="#6a1b9a", hover_color="#4a148c", command=lambda: self.run_cmd(["mtk", "da", "seccfg", "unlock"])).grid(row=1, column=0, padx=5, pady=5)
        ctk.CTkButton(grid, text="Lock Bootloader", command=lambda: self.run_cmd(["mtk", "da", "seccfg", "lock"])).grid(row=1, column=1, padx=5, pady=5)
        return frame

    # ================= ফাংশনালিটি ও লগিং =================
    def switch_tab(self, tab_key):
        for key, frame in self.frames.items():
            frame.pack_forget()
            self.nav_buttons[key].configure(fg_color="transparent")
        self.frames[tab_key].pack(fill="x")
        self.nav_buttons[tab_key].configure(fg_color="#1f538d")

    def log(self, message):
        self.log_box.after(0, lambda: self._append_log(message))

    def _append_log(self, message):
        self.log_box.insert("end", f"{message}\n")
        self.log_box.see("end")

    def stop_process(self):
        if self.active_process and self.active_process.poll() is None:
            self.active_process.terminate()
            self.log("[!] Process ইউজার দ্বারা বন্ধ করা হয়েছে।")
        else:
            self.log("[i] বর্তমানে কোনো প্রসেস চলছে না।")

    def run_cmd(self, cmd):
        def task():
            self.log(f"\n>>> Running: {' '.join(cmd)}")
            try:
                self.active_process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    creationflags=subprocess.CREATE_NO_WINDOW,
                )
                for line in self.active_process.stdout:
                    if line.strip():
                        self.log(line.strip())
                self.active_process.wait()
                self.log(">>> Done.")
            except FileNotFoundError:
                self.log(f"[Error] '{cmd[0]}' পাওয়া যায়নি! সঠিক ফোল্ডার বা ইনস্টলেশন চেক করুন।")
            except Exception as e:
                self.log(f"[Error] {e}")

        threading.Thread(target=task, daemon=True).start()

    def read_adb_info(self):
        def task():
            self.log("\n>>> Searching for ADB device...")
            props = {
                "Brand": "ro.product.brand",
                "Model": "ro.product.model",
                "Android Version": "ro.build.version.release",
                "Security Patch": "ro.build.version.security_patch",
                "Chipset": "ro.board.platform",
            }
            for label, prop in props.items():
                try:
                    res = subprocess.run(
                        ["tools/adb.exe", "shell", "getprop", prop],
                        capture_output=True, text=True, creationflags=subprocess.CREATE_NO_WINDOW
                    )
                    val = res.stdout.strip() or res.stderr.strip()
                    self.log(f"{label}: {val}")
                except FileNotFoundError:
                    self.log("[Error] 'tools/adb.exe' পাওয়া যায়নি!")
                    return

        threading.Thread(target=task, daemon=True).start()


if __name__ == "__main__":
    app = UnlockNo1App()
    app.mainloop()
