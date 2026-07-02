import customtkinter as ctk

# ตั้งค่าธีมของโปรแกรม
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class TicTacToe(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ตั้งค่าหน้าต่างโปรแกรม
        self.title("Tic Tac Toe")
        self.geometry("350x450")
        self.resizable(False, False)

        # ตัวแปรควบคุมเกม
        self.current_player = "X"
        self.board = [""] * 9
        self.score_x = 0
        self.score_o = 0
        self.game_active = True

        # สร้าง UI กระดานและปุ่ม
        self.create_widgets()

    def create_widgets(self):
        # ป้ายแสดงสถานะ (บอกว่าตาใครเล่น)
        self.lbl_status = ctk.CTkLabel(self, text=f"ตาของ: {self.current_player}", font=("Arial", 24, "bold"))
        self.lbl_status.pack(pady=20)

        # เฟรมสำหรับใส่ปุ่มกระดาน OX (ลบ padding ออกแล้ว)
        self.frame_board = ctk.CTkFrame(self, fg_color=("#E9ECEF", "#2A2A35"), corner_radius=15)
        self.frame_board.pack(pady=10, padx=20, fill="both", expand=True)

        # สร้างปุ่ม 9 ปุ่ม
        self.buttons = []
        for i in range(9):
            btn = ctk.CTkButton(
                self.frame_board, 
                text="", 
                font=("Arial", 36, "bold"), 
                width=80, 
                height=80,
                command=lambda idx=i: self.make_move(idx)
            )
            row = i // 3
            col = i % 3
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.buttons.append(btn)

        # เฟรมแสดงคะแนน
        self.frame_score = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_score.pack(pady=10)

        self.lbl_score_x = ctk.CTkLabel(self.frame_score, text=f"Player X: {self.score_x}", font=("Arial", 16))
        self.lbl_score_x.grid(row=0, column=0, padx=20)

        self.lbl_score_o = ctk.CTkLabel(self.frame_score, text=f"Player O: {self.score_o}", font=("Arial", 16))
        self.lbl_score_o.grid(row=0, column=1, padx=20)

        # ปุ่มเริ่มเกมใหม่
        self.btn_reset = ctk.CTkButton(self, text="เริ่มเกมใหม่", command=self.reset_board, fg_color="#FF5722", hover_color="#E64A19")
        self.btn_reset.pack(pady=10)

    def make_move(self, idx):
        # ถ้าช่องนั้นยังว่างและเกมยังไม่จบ
        if self.board[idx] == "" and self.game_active:
            self.board[idx] = self.current_player
            self.buttons[idx].configure(text=self.current_player)

            # เช็คว่ามีคนชนะไหม
            if self.check_winner():
                self.game_active = False
                self.lbl_status.configure(text=f"ผู้ชนะคือ {self.current_player} 🎉")
                self.update_score()
            # เช็คว่าเสมอไหม (ไม่มีช่องว่างเหลือ)
            elif "" not in self.board:
                self.game_active = False
                self.lbl_status.configure(text="เสมอ! 🤝")
            # สลับตาเล่น
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.lbl_status.configure(text=f"ตาของ: {self.current_player}")

    def check_winner(self):
        # เงื่อนไขการชนะ 8 รูปแบบ
        win_conditions = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]
        
        for combo in win_conditions:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != "":
                # เปลี่ยนสีปุ่มที่ชนะให้เป็นสีเขียว
                for idx in combo:
                    self.buttons[idx].configure(fg_color="#4CAF50")
                return True
        return False

    def update_score(self):
        if self.current_player == "X":
            self.score_x += 1
            self.lbl_score_x.configure(text=f"Player X: {self.score_x}")
        else:
            self.score_o += 1
            self.lbl_score_o.configure(text=f"Player O: {self.score_o}")

    def reset_board(self):
        # ล้างกระดานและเริ่มใหม่
        self.board = [""] * 9
        self.current_player = "X"
        self.game_active = True
        self.lbl_status.configure(text=f"ตาของ: {self.current_player}")
        
        # รีเซ็ตปุ่มกลับเป็นค่าเริ่มต้น
        for btn in self.buttons:
            btn.configure(text="", fg_color=["#3B8ED0", "#1F6AA5"])

if __name__ == "__main__":
    app = TicTacToe()
    app.mainloop()