import pygame
import sys
import math

WIDTH, HEIGHT = 400, 550 
LINE_WIDTH = 4
BOARD_SIZE = 4 
SQUARE_SIZE = WIDTH // BOARD_SIZE
BG_COLOR = (10, 10, 10)
LINE_COLOR = (255, 255, 255)
X_COLOR = (0, 255, 200) 
O_COLOR = (255, 0, 100) 
TEXT_COLOR = (255, 255, 255)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('CODSOFT EGO-AI')
font = pygame.font.SysFont('Arial', 16, bold=True) 

class EgoTicTacToe:
    def __init__(self):
       
        self.board = [[' ' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.game_over = False
        self.message = "Beat me if you can..."
        self.btn_rect = pygame.Rect(125, 480, 150, 40)

    def draw_grid(self):
        screen.fill(BG_COLOR)
        for i in range(1, BOARD_SIZE):
            pygame.draw.line(screen, LINE_COLOR, (i * SQUARE_SIZE, 50), (i * SQUARE_SIZE, 450), LINE_WIDTH)
            pygame.draw.line(screen, LINE_COLOR, (0, i * SQUARE_SIZE + 50), (WIDTH, i * SQUARE_SIZE + 50), LINE_WIDTH)
        
        msg_surface = font.render(self.message, True, TEXT_COLOR)
        screen.blit(msg_surface, (WIDTH//2 - msg_surface.get_width()//2, 15))

    def draw_figures(self):
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                center = (c * SQUARE_SIZE + SQUARE_SIZE//2, r * SQUARE_SIZE + 50 + SQUARE_SIZE//2)
                if self.board[r][c] == 'X':
                    pygame.draw.line(screen, X_COLOR, (center[0]-25, center[1]-25), (center[0]+25, center[1]+25), 7)
                    pygame.draw.line(screen, X_COLOR, (center[0]+25, center[1]-25), (center[0]-25, center[1]+25), 7)
                elif self.board[r][c] == 'O':
                    pygame.draw.circle(screen, O_COLOR, center, 30, 6)

    def check_winner(self, p):
        # Row/Col wins [cite: 39]
        for i in range(BOARD_SIZE):
            if all(self.board[i][j] == p for j in range(BOARD_SIZE)): return True
            if all(self.board[j][i] == p for j in range(BOARD_SIZE)): return True
        # Diagonal wins
        if all(self.board[i][i] == p for i in range(BOARD_SIZE)): return True
        if all(self.board[i][BOARD_SIZE-1-i] == p for i in range(BOARD_SIZE)): return True
        return False

    def is_full(self):
        return all(self.board[r][c] != ' ' for r in range(BOARD_SIZE) for c in range(BOARD_SIZE))

    def minimax(self, board, depth, alpha, beta, is_maximizing):
        # Alpha-Beta Pruning logic for speed [cite: 44]
        if self.check_winner('O'): return 1
        if self.check_winner('X'): return -1
        if self.is_full() or depth >= 4: return 0 

        if is_maximizing:
            best = -math.inf
            for r in range(BOARD_SIZE):
                for c in range(BOARD_SIZE):
                    if board[r][c] == ' ':
                        board[r][c] = 'O'
                        score = self.minimax(board, depth + 1, alpha, beta, False)
                        board[r][c] = ' '
                        best = max(best, score)
                        alpha = max(alpha, score)
                        if beta <= alpha: break
            return best
        else:
            best = math.inf
            for r in range(BOARD_SIZE):
                for c in range(BOARD_SIZE):
                    if board[r][c] == ' ':
                        board[r][c] = 'X'
                        score = self.minimax(board, depth + 1, alpha, beta, True)
                        board[r][c] = ' '
                        best = min(best, score)
                        beta = min(beta, score)
                        if beta <= alpha: break
            return best

    def ai_move(self):
        best_score = -math.inf
        move = None
        for r in range(BOARD_SIZE):
            for c in range(BOARD_SIZE):
                if self.board[r][c] == ' ':
                    self.board[r][c] = 'O'
                    score = self.minimax(self.board, 0, -math.inf, math.inf, False)
                    self.board[r][c] = ' '
                    if score > best_score:
                        best_score, move = score, (r, c)
        if move: self.board[move[0]][move[1]] = 'O'

    def handle_end_game(self, winner):
        self.game_over = True
        # Your specific psychological triggers
        if winner == 'X':
            self.message = "Luck... next game I'll win!"
        elif winner == 'O':
            self.message = "I am superior. Better luck next time."
        else:
            self.message = "Another round? Let's see who wins."

    def reset(self):
        self.board = [[' ' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.game_over = False
        self.message = "Try again, if you dare."

# --- MAIN LOOP ---
game = EgoTicTacToe()
while True:
    game.draw_grid()
    game.draw_figures()
    
    if game.game_over:
        pygame.draw.rect(screen, (50, 50, 50), game.btn_rect, border_radius=8)
        btn_text = font.render("PLAY AGAIN", True, TEXT_COLOR)
        screen.blit(btn_text, (game.btn_rect.centerx - btn_text.get_width()//2, game.btn_rect.centery - 8))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game.game_over and game.btn_rect.collidepoint(event.pos):
                game.reset()
            elif not game.game_over:
                x, y = event.pos
                if 50 < y < 450:
                    row, col = (y - 50) // SQUARE_SIZE, x // SQUARE_SIZE
                    if game.board[row][col] == ' ':
                        game.board[row][col] = 'X'
                        if game.check_winner('X'): game.handle_end_game('X')
                        elif game.is_full(): game.handle_end_game(None)
                        else:
                            game.ai_move()
                            if game.check_winner('O'): game.handle_end_game('O')
                            elif game.is_full(): game.handle_end_game(None)

    pygame.display.update()