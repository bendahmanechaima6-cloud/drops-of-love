import sys
import sys
import random

from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QVBoxLayout,
    QPushButton,
    QProgressBar,
    QMessageBox
)

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("💖 Drops of Love")
window.resize(450, 650)

water = 0
goal = 2000

messages = [
    "🌸 You're doing great!",
    "💖 Keep taking care of yourself.",
    "✨ One sip at a time.",
    "🌷 Stay healthy, birthday girl!",
    "💕 I'm proud of you.",
    "🦋 Keep shining."
]

layout = QVBoxLayout()

# TITLE
title = QLabel("💖 Drops of Love 💖")

title.setStyleSheet("""
font-size:28px;
font-weight:bold;
color:#ff4d94;
""")

layout.addWidget(title)

# BIRTHDAY MESSAGE
birthday_message = QLabel("""
Happy Birthday Sis 🎂

I made this little app
just for you.

Drink water,
stay healthy,
and keep smiling.

❤️
""")

birthday_message.setStyleSheet("""
font-size:16px;
color:#555555;
""")

layout.addWidget(birthday_message)

# CAT MASCOT
cat_label = QLabel("😺")

cat_label.setStyleSheet("""
font-size:80px;
""")

layout.addWidget(cat_label)

# PROGRESS BAR
progress = QProgressBar()
progress.setValue(0)

layout.addWidget(progress)

# COUNTER
counter = QLabel("0 / 2000 ml")

counter.setStyleSheet("""
font-size:18px;
font-weight:bold;
""")

layout.addWidget(counter)

# RANDOM MESSAGE
message_label = QLabel("💖 Ready for your first glass?")

message_label.setStyleSheet("""
font-size:14px;
""")

layout.addWidget(message_label)

# DRINK BUTTON
drink_button = QPushButton("💧 +250 ml")

layout.addWidget(drink_button)

# SECRET LETTER BUTTON
letter_button = QPushButton("💌 Secret Letter")

layout.addWidget(letter_button)


def add_water():
    global water

    water += 250

    if water > goal:
        water = goal

    percentage = int((water / goal) * 100)

    progress.setValue(percentage)

    counter.setText(f"{water} / {goal} ml")

    message_label.setText(random.choice(messages))

    if water < 1000:
        cat_label.setText("😺")
    elif water < 2000:
        cat_label.setText("😸")
    else:
        cat_label.setText("😻")

        QMessageBox.information(
            window,
            "Goal Reached 🎉",
            """
Congratulations!

You drank enough water today 💧

I am proud of you ❤️

Happy Birthday 🎂
"""
        )


def open_letter():
    QMessageBox.information(
        window,
        "For My Sister ❤️",
        """
Dear Sis,

Happy Birthday 🎂

I know life gets busy,
and sometimes you forget
to take care of yourself.

That's why I made this little app.

Every time you see it,
remember that someone loves you,
cares about you,
and wants you to stay healthy.

Keep smiling.
Keep shining.

Love,
SEVAN ❤️
"""
    )


drink_button.clicked.connect(add_water)
letter_button.clicked.connect(open_letter)

window.setLayout(layout)

window.setStyleSheet("""
QWidget{
    background-color:#fff5fa;
}

QPushButton{
    background-color:#ff66a3;
    color:white;
    border:none;
    border-radius:15px;
    padding:12px;
    font-size:16px;
    font-weight:bold;
}

QPushButton:hover{
    background-color:#ff4d94;
}

QProgressBar{
    border:2px solid #ff99c8;
    border-radius:10px;
    text-align:center;
    height:25px;
}

QProgressBar::chunk{
    background-color:#ff66a3;
    border-radius:10px;
}
""")

window.show()

sys.exit(app.exec())