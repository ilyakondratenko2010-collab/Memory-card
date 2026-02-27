from random import randint

from PyQt5.QtCore import Qt 
from PyQt5.QtWidgets import(
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QRadioButton,
    QGroupBox,
    QButtonGroup
)

app = QApplication([])
main_window = QWidget()
main_window.resize(400,200)
main_window.setWindowTitle('Memory Card')
point_score = 0

class Question():
    def __init__ (self,text_question,answer0,answer1,answer2,answer3,right_answer):
        self.question = text_question
        self.answers = [answer0,answer1,answer2,answer3]
        self.right_answer = right_answer

def show_question():
    result_box.hide()
    answer_box.show()
    say_button.setText('Ответить')

def show_result():
    answer_box.hide()
    result_box.show()
    say_button.setText('Следующий вопрос')
    checked_button = buttons_group.checkedButton()
    buttons_group.setExclusive(False)
    checked_button.setChecked(False)
    buttons_group.setExclusive(True)
    if checked_button.text() == right_answer_label.text():
        answer_result_label.setText('Верно!')
        global point_score
        point_score += 1
    else:
        answer_result_label.setText('Ошибка!')

def button_clicked():
    if say_button.text() == 'Ответить':
        show_result()
    elif say_button.text() == 'Следующий вопрос' and len(question_nums) > 0:
        ask_question()
        show_question()
    elif say_button.text() == 'Завершить':
        main_window.close()
    else:
        say_button.setText('Завершить')
        question_label.hide()
        global point_score
        results = 'Правильных ответов:' + str(point_score)
        answer_result_label.setText('Поздравляем! Вы ответили на все вопросы!')
        right_answer_label.setText(results)

def ask_question():
    rand_idx = randint(0 ,len(question_nums) - 1)
    rand_num = question_nums.pop(rand_idx)
    rand_question = questions[rand_num]
    question_label.setText(rand_question.question)
    answer_button0.setText(rand_question.answers[0])
    answer_button1.setText(rand_question.answers[1])
    answer_button2.setText(rand_question.answers[2])
    answer_button3.setText(rand_question.answers[3])
    right_answer_label.setText(rand_question.right_answer)

questions = [
    Question('. . ?','.','. .','. . .','. . . .','.'),
    Question('. . . ?','.','. .','. . .','. . . .','. .'),
    Question('. ?','.','. .','. . .','. . . .','. . . .'),
    Question('. . . . ?','.','. .','. . .','. . . .','. . .')
]

question_nums = list(range(0, len(questions)))

main_Vline = QVBoxLayout()
answer_box_Vline = QVBoxLayout()
answer_Hline = QHBoxLayout()
answer_Hline1 = QHBoxLayout()
result_box_Vline = QVBoxLayout()

question_label = QLabel('Вопрос')
answer_box = QGroupBox('Варианты ответов')
result_box = QGroupBox('Результат теста')
say_button = QPushButton('Ответить')

answer_button0 = QRadioButton('Ответ 1')
answer_button1 = QRadioButton('Ответ 2')
answer_button2 = QRadioButton('Ответ 3')
answer_button3 = QRadioButton('Ответ 4')
buttons_group = QButtonGroup()
buttons_group.addButton(answer_button0, 1)
buttons_group.addButton(answer_button1, 2)
buttons_group.addButton(answer_button2, 3)
buttons_group.addButton(answer_button3, 4)

answer_Hline.addWidget(answer_button0, alignment=Qt.AlignCenter)
answer_Hline.addWidget(answer_button1, alignment=Qt.AlignCenter)
answer_Hline1.addWidget(answer_button2, alignment=Qt.AlignCenter)
answer_Hline1.addWidget(answer_button3, alignment=Qt.AlignCenter)

answer_box_Vline.addLayout(answer_Hline)
answer_box_Vline.addLayout(answer_Hline1)
answer_box.setLayout(answer_box_Vline)

answer_result_label = QLabel('Результат ответа')
right_answer_label = QLabel('Правильный ответ')

result_box_Vline.addWidget(answer_result_label)
result_box_Vline.addWidget(right_answer_label, alignment=Qt.AlignCenter)
result_box.setLayout(result_box_Vline)

main_Vline.addWidget(question_label, alignment=Qt.AlignCenter)
main_Vline.addWidget(answer_box, alignment=Qt.AlignCenter)
main_Vline.addWidget(result_box, alignment=Qt.AlignCenter)
main_Vline.addWidget(say_button, alignment=Qt.AlignCenter)

result_box.hide()

main_window.setLayout(main_Vline)

say_button.clicked.connect(button_clicked)

ask_question()

main_window.show()
app.exec_()