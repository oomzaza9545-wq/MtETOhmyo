import customtkinter as ctk
from tkinter import messagebox

# ตั้งค่าธีมสีของโปรแกรม (System = ตามโหมดของคอมพิวเตอร์)
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class TicTacToe(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ตั้งค่าหน้าต่างโปรแกรม
        self.title("เกม XO สุดมินิมอล ⭕❌")
        self.geometry("380x520")
        self.resizable(False, False)
        self.configure(fg_color=("#F0F4F8", "#1E1E24"))

        # ตัวแปรระบบเกม
        self.current_player = "X"
        self.board = [""] * 9
        self.score_x = 0
        self.score_o = 0
        self.game_active = True

        # ส่วนหัว: แสดงคะแนนปัจจุบัน
        self.score_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.score_frame.pack(pady=20)

        self.lbl_score_x = ctk.CTkLabel(self.score_frame, text="Player X: 0", font=("Segoe UI", 16, "bold"), text_color="#E53935")
        self.lbl_score_x.grid(row=0, column=0, padx=20)

        self.lbl_status = ctk.CTkLabel(self.score_frame, text="ตาของ X", font=("Segoe UI", 16, "bold"), text_color=("#333333", "#FFFFFF"))
        self.lbl_status.grid(row=0, column=1, padx=10)

        self.lbl_score_o = ctk.CTkLabel(self.score_frame, text="Player O: 0", font=("Segoe UI", 16, "bold"), text_color="#1E88E5")
        self.lbl_score_o.grid(row=0, column=2, padx=20)

        # ส่วนพื้นที่กระดานเกม (Grid 3x3)
        self.board_frame = ctk.CTkFrame(self, fg_color=("#E9ECEF", "#2A2A35"), corner_radius=15, padding=10)
        self.board_frame.pack(padx=20, pady=10, fill="both", expand=True)

        self.buttons = []
        for i in range(9):
            row = i // 3
            col = i % 3
            btn = ctk.CTkButton(
                self.board_frame,
                text="",
                font=("Segoe UI", 36, "bold"),
                fg_color=("#FFFFFF", "#1E1E24"),
                hover_color=("#F8F9FA", "#3A3A4A"),
                text_color=("#333333", "#FFFFFF"),
                corner_radius=10,
                command=lambda idx=i: self.make_move(idx)
            )
            btn.grid(row=row, column=col, padx=6, pady=6, sticky="nsew")
            self.buttons.append(btn)

        # ตั้งค่าให้ Grid ขยายตัวเท่าๆ กันทุกช่อง
        for i in range(3):
            self.board_frame.grid_columnconfigure(i, weight=1)
            self.board_frame.grid_rowconfigure(i, weight=1)

        # ปุ่ม Reset เกม
        self.btn_reset = ctk.CTkButton(
            self,
            text="เริ่มกระดานใหม่",
            font=("Segoe UI", 14, "bold"),
            fg_color=("#4FACFE", "#00F2FE"),
            text_color="#FFFFFF",
            hover_color=("#00F2FE", "#4FACFE"),
            corner_radius=12,
            height=40,
            command=self.reset_board
        )
        self.btn_reset.pack(pady=20)

    def make_move(self, idx):
        # ตรวจสอบว่าช่องว่างอยู่หรือไม่ และเกมยังไม่จบ
        if self.board[idx] == "" and self.game_active:
            self.board[idx] = self.current_player
            
            # เปลี่ยนสีตัวอักษรตามผู้เล่น (X สีแดง / O สีน้ำเงิน)
            color = "#E53935" if self.current_player == "X" else "#1E88E5"
            self.buttons[idx].configure(text=self.current_player, text_color=color)

            # ตรวจสอบการชนะ
            if self.check_winner():
                self.game_active = False
                self.lbl_status.configure(text=f"ผู้ชนะคือ {self.current_player}! 🎉")
                self.update_score()
            # ตรวจสอบการเสมอ
            elif "" not in self.board:
                self.game_active = False
                self.lbl_status.configure(text="เสมอกัน! 🤝")
            # สลับตาผู้เล่น
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.lbl_status.configure(text=f"ตาของ {self.current_player}")

    def check_winner(self):
        # เงื่อนไขการชนะทั้งหมด 8 รูปแบบ (แนวนอน แนวตั้ง แนวทแยง)
        win_conditions = [, [3, 4, 5], [6, 7, 8],  # แนวนอน, [1, 4, 7], [2, 5, 8],  # แนวตั้ง, [2, 4, 6]              # แนวทแยง
        ]

        for combo in win_conditions:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != "":
                # ไฮไลต์ปุ่มที่ทำให้ชนะเป็นสีเขียวอ่อน
                for idx in combo:
                    self.buttons[idx].configure(fg_color=("#C8E6C9", "#2E7D32"), text_color="#FFFFFF")
                return True
        return False

    def update_score(self):
        if self.current_player == "X":
            self.score_x += 1
            self.lbl_score_x.configure(text=f"Player X: {self.score_x}")
        else:
            self.score_y += 1 if hasattr(self, 'score_y') else 0 # ป้องกันตัวแปรผิดพลาด
            self.score_o += 1
            self.lbl_score_o.configure(text=f"Player O: {self.score_o}")

    def reset_board(self):
        # ล้างข้อมูลกระดานเพื่อเริ่มตาใหม่
        self.board = [""] * 9
        self.current_player = "X"
        self.game_active = True
        self.lbl_status.configure(text="ตาของ X")
        
        # รีเซ็ตปุ่มกดทั้งหมดกลับเป็นค่าเริ่มต้น
        for btn in self.buttons:
            btn.configure(text="", fg_color=("#FFFFFF", "#1E1E24"), hover_color=("#F8F9FA", "#3A3A4A"))

if __name__ == "__main__":
    app = TicTacToe()
    app.mainloop()
