# 'pip install PySide6' tarvitaan 
import sys
import random
import winsound
from PySide6.QtWidgets import QApplication, QGraphicsView, QGraphicsScene, QMenu
from PySide6.QtGui import QPainter, QPen, QBrush, QFont, QColor, QRadialGradient, QPainterPath
from PySide6.QtCore import Qt, QTimer

# vakiot
CELL_SIZE = 20
GRID_WIDTH = 20
GRID_HEIGHT = 15

class SnakeGame(QGraphicsView):
    def __init__(self):
        super().__init__()

        self.setScene(QGraphicsScene(self))
        self.setRenderHint(QPainter.Antialiasing)
        self.setSceneRect(0, 0, CELL_SIZE * GRID_WIDTH, CELL_SIZE * GRID_HEIGHT)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_game)

        self.game_started = False
        self.init_screen()

    def keyPressEvent(self, event):
        key = event.key()
        
        if not self.game_started:
            if key == event.key():
                self.game_started = True
            self.scene().clear()
            self.start_game()

        if key in (Qt.Key_Left, Qt.Key_Right, Qt.Key_Up, Qt.Key_Down):
            # päivitetään suunta vain jos se ei ole vastakkainen valitulle suunnalle
            if key == Qt.Key_Left and self.direction != Qt.Key_Right:
                self.direction = key
            elif key == Qt.Key_Right and self.direction != Qt.Key_Left:
                self.direction = key
            elif key == Qt.Key_Up and self.direction != Qt.Key_Down:
                self.direction = key
            elif key == Qt.Key_Down and self.direction != Qt.Key_Up:
                self.direction = key

    def update_game(self):
        head_x, head_y = self.snake[0]

        if self.direction == Qt.Key_Left:
            new_head = (head_x - 1, head_y)
        elif self.direction == Qt.Key_Right:
            new_head = (head_x + 1, head_y)
        elif self.direction == Qt.Key_Up:
            new_head = (head_x, head_y - 1)
        elif self.direction == Qt.Key_Down:
            new_head = (head_x, head_y + 1)

        # board limits
        if new_head in self.snake or not (0 <= new_head[0] < GRID_WIDTH) or not (0 <= new_head[1] < GRID_HEIGHT):
            self.timer.stop()
            # Game over text
            game_over_text = self.scene().addText("Game Over", QFont("Arial", 24))
            new_game_text = self.scene().addText("Press any key to start a new game", QFont("Arial", 18))
            text_width = game_over_text.boundingRect().width()
            text_x = (self.width() - text_width) / 2
            game_over_text.setPos(text_x, GRID_HEIGHT * CELL_SIZE / 2)

            new_game_text_width = new_game_text.boundingRect().width()
            new_game_text_x = (self.width() - new_game_text_width) / 2
            new_game_text.setPos(new_game_text_x, GRID_HEIGHT * CELL_SIZE / 2 + 40)
            winsound.Beep(1000, 500)

            self.game_started = False

            return
        
        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.food = self.spawn_food()
            winsound.Beep(800, 200)
            if self.score == self.level_limit:
                self.level_limit += 5
                self.timer_delay *= 0.9
                self.timer.setInterval(self.timer_delay)
        else:
            self.snake.pop()

        self.print_game()

    def print_game(self):
        self.scene().clear()
        self.draw_food()
        self.draw_snake()

        self.scene().addText(f"Score: {self.score}", QFont("Arial", 12))

    def draw_food(self):
        # omena: punainen runko, ruskea varsi ja vihreä lehti
        c = CELL_SIZE
        x = self.food[0] * c
        y = self.food[1] * c

        grad = QRadialGradient(x + c * 0.35, y + c * 0.45, c * 0.6)
        grad.setColorAt(0, QColor(255, 120, 120))
        grad.setColorAt(1, QColor(180, 0, 0))
        self.scene().addEllipse(x + c * 0.1, y + c * 0.2, c * 0.8, c * 0.75,
                                QPen(QColor(120, 0, 0), 1), QBrush(grad))

        stem_pen = QPen(QColor(100, 60, 20), 2)
        stem_pen.setCapStyle(Qt.RoundCap)
        self.scene().addLine(x + c * 0.5, y + c * 0.25, x + c * 0.55, y + c * 0.03, stem_pen)

        leaf = QPainterPath()
        leaf.moveTo(x + c * 0.55, y + c * 0.12)
        leaf.quadTo(x + c * 0.75, y - c * 0.05, x + c * 0.9, y + c * 0.1)
        leaf.quadTo(x + c * 0.72, y + c * 0.25, x + c * 0.55, y + c * 0.12)
        self.scene().addPath(leaf, QPen(QColor(20, 100, 20), 1), QBrush(QColor(60, 170, 60)))

    def draw_snake(self):
        # mato: pyöreä, hännästä kapeneva runko ja pää silmineen
        c = CELL_SIZE
        centers = [((sx + 0.5) * c, (sy + 0.5) * c) for sx, sy in self.snake]
        n = len(centers)
        outline_color = QColor(20, 90, 20)
        body_color = QColor(70, 180, 70)

        # runko piirretään hännästä päätä kohti, ensin ääriviiva ja sitten täyttö
        for color, shrink in ((outline_color, 0), (body_color, 4)):
            for i in range(n - 1, 0, -1):
                t = i / (n - 1)  # 1 = häntä, pienempi = lähempänä päätä
                width = c * (0.85 - 0.45 * t) - shrink
                pen = QPen(color, max(width, 1))
                pen.setCapStyle(Qt.RoundCap)
                pen.setJoinStyle(Qt.RoundJoin)
                x1, y1 = centers[i]
                x2, y2 = centers[i - 1]
                self.scene().addLine(x1, y1, x2, y2, pen)

        # pään suunta lasketaan kahdesta ensimmäisestä palasta
        hx, hy = centers[0]
        if n > 1:
            dx = self.snake[0][0] - self.snake[1][0]
            dy = self.snake[0][1] - self.snake[1][1]
        else:
            dx, dy = 1, 0
        px, py = -dy, dx  # kohtisuora suunta silmiä varten

        # kieli
        tongue_pen = QPen(QColor(220, 30, 30), 1.5)
        tongue_pen.setCapStyle(Qt.RoundCap)
        tip_x = hx + dx * c * 0.65
        tip_y = hy + dy * c * 0.65
        self.scene().addLine(hx + dx * c * 0.4, hy + dy * c * 0.4, tip_x, tip_y, tongue_pen)
        self.scene().addLine(tip_x, tip_y, tip_x + (dx + px) * c * 0.1, tip_y + (dy + py) * c * 0.1, tongue_pen)
        self.scene().addLine(tip_x, tip_y, tip_x + (dx - px) * c * 0.1, tip_y + (dy - py) * c * 0.1, tongue_pen)

        # pää
        r = c * 0.5
        head_grad = QRadialGradient(hx - dx * c * 0.1, hy - dy * c * 0.1, r)
        head_grad.setColorAt(0, QColor(110, 210, 110))
        head_grad.setColorAt(1, QColor(50, 150, 50))
        self.scene().addEllipse(hx - r, hy - r, 2 * r, 2 * r,
                                QPen(outline_color, 2), QBrush(head_grad))

        # silmät
        eye_r = c * 0.13
        pupil_r = c * 0.065
        for side in (1, -1):
            ex = hx + dx * c * 0.12 + px * c * 0.2 * side
            ey = hy + dy * c * 0.12 + py * c * 0.2 * side
            self.scene().addEllipse(ex - eye_r, ey - eye_r, 2 * eye_r, 2 * eye_r,
                                    QPen(Qt.black, 0.5), QBrush(Qt.white))
            pupil_x = ex + dx * c * 0.05
            pupil_y = ey + dy * c * 0.05
            self.scene().addEllipse(pupil_x - pupil_r, pupil_y - pupil_r, 2 * pupil_r, 2 * pupil_r,
                                    QPen(Qt.NoPen), QBrush(Qt.black))
        
    def start_game(self):
        self.direction = Qt.Key_Right
        self.snake = [(5, 5), (5, 6), (5, 7)]
        self.timer.start(300)
        self.food = self.spawn_food()
        self.score = 0
        self.level_limit = 5
        self.timer_delay = 300

        self.timer.start(self.timer_delay)

    def spawn_food(self):
        while True:
            x = random.randint(0, GRID_WIDTH - 1)
            y = random.randint(0, GRID_HEIGHT - 1)
            if (x, y) not in self.snake:
                return x, y

    def init_screen(self):
        start_text = self.scene().addText("Press any key to start", QFont("Arial", 18))
        text_width = start_text.boundingRect().width()
        text_x = (self.width() - text_width) / 5
        start_text.setPos(text_x, GRID_HEIGHT * CELL_SIZE / 2)

def main():
    app = QApplication(sys.argv)
    game = SnakeGame()
    game.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()