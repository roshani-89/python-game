import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("❌ Tic Tac Toe ⭕")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")
        
        # Game state
        self.board = ['' for _ in range(9)]
        self.current_player = 'X'  # Player is always X
        self.game_mode = None  # Will be set: 'pvp' or 'ai'
        self.game_active = False
        
        # Scores
        self.score_x = 0
        self.score_o = 0
        self.score_draw = 0
        
        # Colors
        self.bg_color = "#1a1a2e"
        self.button_bg = "#16213e"
        self.button_hover = "#0f3460"
        self.x_color = "#e94560"
        self.o_color = "#3fc1c9"
        
        self.create_mode_selection()
    
    def create_mode_selection(self):
        # Mode selection screen
        self.mode_frame = tk.Frame(self.root, bg=self.bg_color, padx=40, pady=40)
        self.mode_frame.pack()
        
        title = tk.Label(
            self.mode_frame,
            text="❌ TIC TAC TOE ⭕",
            font=("Arial", 32, "bold"),
            bg=self.bg_color,
            fg="white"
        )
        title.pack(pady=20)
        
        subtitle = tk.Label(
            self.mode_frame,
            text="Choose Game Mode",
            font=("Arial", 18),
            bg=self.bg_color,
            fg="#aaaaaa"
        )
        subtitle.pack(pady=10)
        
        # AI Mode button
        ai_btn = tk.Button(
            self.mode_frame,
            text="🤖 Play vs AI",
            font=("Arial", 18, "bold"),
            bg=self.x_color,
            fg="white",
            activebackground="#c93a52",
            activeforeground="white",
            width=20,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=lambda: self.start_game('ai')
        )
        ai_btn.pack(pady=15)
        
        # PvP Mode button
        pvp_btn = tk.Button(
            self.mode_frame,
            text="👥 Player vs Player",
            font=("Arial", 18, "bold"),
            bg=self.o_color,
            fg="white",
            activebackground="#36a8af",
            activeforeground="white",
            width=20,
            height=2,
            relief=tk.FLAT,
            cursor="hand2",
            command=lambda: self.start_game('pvp')
        )
        pvp_btn.pack(pady=15)
        
        info = tk.Label(
            self.mode_frame,
            text="AI Mode: Unbeatable AI!\nPvP Mode: Play with a friend",
            font=("Arial", 12),
            bg=self.bg_color,
            fg="#888888",
            justify=tk.CENTER
        )
        info.pack(pady=20)
    
    def start_game(self, mode):
        self.game_mode = mode
        self.game_active = True
        self.mode_frame.destroy()
        self.create_game_board()
    
    def create_game_board(self):
        # Main container
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=20)
        main_frame.pack()
        
        # Title
        mode_text = "vs AI 🤖" if self.game_mode == 'ai' else "Player vs Player 👥"
        title = tk.Label(
            main_frame,
            text=f"Tic Tac Toe - {mode_text}",
            font=("Arial", 24, "bold"),
            bg=self.bg_color,
            fg="white"
        )
        title.grid(row=0, column=0, columnspan=3, pady=15)
        
        # Score board
        score_frame = tk.Frame(main_frame, bg=self.bg_color)
        score_frame.grid(row=1, column=0, columnspan=3, pady=10)
        
        self.score_label_x = tk.Label(
            score_frame,
            text=f"❌ X: {self.score_x}",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.x_color,
            width=10
        )
        self.score_label_x.pack(side=tk.LEFT, padx=10)
        
        self.score_label_draw = tk.Label(
            score_frame,
            text=f"🤝 Draw: {self.score_draw}",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg="#aaaaaa",
            width=10
        )
        self.score_label_draw.pack(side=tk.LEFT, padx=10)
        
        self.score_label_o = tk.Label(
            score_frame,
            text=f"⭕ O: {self.score_o}",
            font=("Arial", 16, "bold"),
            bg=self.bg_color,
            fg=self.o_color,
            width=10
        )
        self.score_label_o.pack(side=tk.LEFT, padx=10)
        
        # Current turn indicator
        self.turn_label = tk.Label(
            main_frame,
            text="Your Turn (X)",
            font=("Arial", 18, "bold"),
            bg=self.bg_color,
            fg=self.x_color
        )
        self.turn_label.grid(row=2, column=0, columnspan=3, pady=10)
        
        # Game board
        self.buttons = []
        for i in range(9):
            row = i // 3 + 3
            col = i % 3
            
            btn = tk.Button(
                main_frame,
                text="",
                font=("Arial", 40, "bold"),
                width=4,
                height=2,
                bg=self.button_bg,
                fg="white",
                activebackground=self.button_hover,
                relief=tk.FLAT,
                cursor="hand2",
                command=lambda idx=i: self.make_move(idx)
            )
            btn.grid(row=row, column=col, padx=5, pady=5)
            self.buttons.append(btn)
        
        # Control buttons
        control_frame = tk.Frame(main_frame, bg=self.bg_color)
        control_frame.grid(row=6, column=0, columnspan=3, pady=20)
        
        reset_btn = tk.Button(
            control_frame,
            text="🔄 New Game",
            font=("Arial", 14, "bold"),
            bg="#f39c12",
            fg="white",
            activebackground="#e67e22",
            width=12,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.reset_game
        )
        reset_btn.pack(side=tk.LEFT, padx=10)
        
        change_mode_btn = tk.Button(
            control_frame,
            text="🎮 Change Mode",
            font=("Arial", 14, "bold"),
            bg="#9b59b6",
            fg="white",
            activebackground="#8e44ad",
            width=12,
            relief=tk.FLAT,
            cursor="hand2",
            command=self.change_mode
        )
        change_mode_btn.pack(side=tk.LEFT, padx=10)
    
    def make_move(self, index):
        if not self.game_active or self.board[index] != '':
            return
        
        # Player's move
        self.board[index] = self.current_player
        self.buttons[index].config(
            text=self.current_player,
            fg=self.x_color if self.current_player == 'X' else self.o_color,
            state=tk.DISABLED
        )
        
        # Check for winner
        winner = self.check_winner()
        if winner:
            self.end_game(winner)
            return
        
        # Check for draw
        if '' not in self.board:
            self.end_game('Draw')
            return
        
        # Switch player
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.update_turn_label()
        
        # AI's turn
        if self.game_mode == 'ai' and self.current_player == 'O':
            self.root.after(500, self.ai_move)
    
    def ai_move(self):
        if not self.game_active:
            return
        
        # Minimax AI (unbeatable)
        best_score = -float('inf')
        best_move = None
        
        for i in range(9):
            if self.board[i] == '':
                self.board[i] = 'O'
                score = self.minimax(self.board, 0, False)
                self.board[i] = ''
                
                if score > best_score:
                    best_score = score
                    best_move = i
        
        if best_move is not None:
            self.make_move(best_move)
    
    def minimax(self, board, depth, is_maximizing):
        winner = self.check_winner()
        
        if winner == 'O':
            return 10 - depth
        elif winner == 'X':
            return depth - 10
        elif '' not in board:
            return 0
        
        if is_maximizing:
            best_score = -float('inf')
            for i in range(9):
                if board[i] == '':
                    board[i] = 'O'
                    score = self.minimax(board, depth + 1, False)
                    board[i] = ''
                    best_score = max(score, best_score)
            return best_score
        else:
            best_score = float('inf')
            for i in range(9):
                if board[i] == '':
                    board[i] = 'X'
                    score = self.minimax(board, depth + 1, True)
                    board[i] = ''
                    best_score = min(score, best_score)
            return best_score
    
    def check_winner(self):
        # Winning combinations
        wins = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]              # Diagonals
        ]
        
        for combo in wins:
            if (self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != ''):
                # Highlight winning combination
                for i in combo:
                    self.buttons[i].config(bg="#27ae60")
                return self.board[combo[0]]
        
        return None
    
    def end_game(self, result):
        self.game_active = False
        
        if result == 'X':
            self.score_x += 1
            message = "🎉 You Win! (X)" if self.game_mode == 'ai' else "🎉 Player X Wins!"
            color = self.x_color
        elif result == 'O':
            self.score_o += 1
            message = "🤖 AI Wins! (O)" if self.game_mode == 'ai' else "🎉 Player O Wins!"
            color = self.o_color
        else:
            self.score_draw += 1
            message = "🤝 It's a Draw!"
            color = "#aaaaaa"
        
        self.turn_label.config(text=message, fg=color)
        self.update_scores()
        
        # Show message after a delay
        self.root.after(1000, lambda: messagebox.showinfo("Game Over", message))
    
    def update_turn_label(self):
        if self.current_player == 'X':
            text = "Your Turn (X)" if self.game_mode == 'ai' else "Player X's Turn"
            color = self.x_color
        else:
            text = "AI's Turn (O)" if self.game_mode == 'ai' else "Player O's Turn"
            color = self.o_color
        
        self.turn_label.config(text=text, fg=color)
    
    def update_scores(self):
        self.score_label_x.config(text=f"❌ X: {self.score_x}")
        self.score_label_o.config(text=f"⭕ O: {self.score_o}")
        self.score_label_draw.config(text=f"🤝 Draw: {self.score_draw}")
    
    def reset_game(self):
        self.board = ['' for _ in range(9)]
        self.current_player = 'X'
        self.game_active = True
        
        for btn in self.buttons:
            btn.config(text="", state=tk.NORMAL, bg=self.button_bg)
        
        self.turn_label.config(
            text="Your Turn (X)" if self.game_mode == 'ai' else "Player X's Turn",
            fg=self.x_color
        )
    
    def change_mode(self):
        # Clear everything and go back to mode selection
        for widget in self.root.winfo_children():
            widget.destroy()
        
        self.board = ['' for _ in range(9)]
        self.current_player = 'X'
        self.game_active = False
        self.create_mode_selection()

def main():
    print("=" * 60)
    print("❌ TIC TAC TOE ⭕")
    print("=" * 60)
    print("\n✨ NO INSTALLATION REQUIRED! ✨")
    print("\nGame Modes:")
    print("  🤖 AI Mode - Play against unbeatable AI")
    print("  👥 PvP Mode - Play with a friend")
    print("\nHow to Play:")
    print("  • Click on empty squares to place X or O")
    print("  • Get 3 in a row (horizontal, vertical, or diagonal) to win")
    print("  • In AI mode, you're always X (first player)")
    print("\nControls:")
    print("  🔄 New Game - Start a fresh game")
    print("  🎮 Change Mode - Switch between AI and PvP")
    print("\nGood Luck! 🎮")
    print("=" * 60)
    
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()

if __name__ == "__main__":
    main()