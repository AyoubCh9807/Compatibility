# === Imports ===
# Scikit
from sklearn.tree import DecisionTreeRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
import pandas as pd
# QT
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLineEdit, QLabel, QFrame, QGraphicsDropShadowEffect, 
)
from PySide6.QtCore import QPropertyAnimation, QEasingCurve, Qt
from PySide6.QtGui import QColor
import sys


def main():
    # === 1. Training data ===
    character_pairs = [
        {"char1": "Astrea", "char2": "Griffy", "age_dif": 15, "shared_interests": 5,
         "align_1": "Hero", "align_2": "Villain", "personality_1": "Savage", "personality_2": "Aggressive"},
        {"char1": "Astrea", "char2": "McKenzie", "age_dif": 0, "shared_interests": 3,
         "align_1": "Hero", "align_2": "Hero", "personality_1": "Savage", "personality_2": "Optimistic"},
        {"char1": "Astrea", "char2": "Tyrone", "age_dif": 6, "shared_interests": 2,
         "align_1": "Hero", "align_2": "Villain", "personality_1": "Savage", "personality_2": "Bad Boy"},
        {"char1": "Astrea", "char2": "Elliot", "age_dif": 4, "shared_interests": 2,
         "align_1": "Hero", "align_2": "Hero", "personality_1": "Savage", "personality_2": "Nice"},
    ]
    scores = [0.95, 0.8, 0.85, 0.82]
    df = pd.DataFrame(character_pairs)

    # === 2. Features & preprocessing ===
    cat_features = ["char1", "char2", "align_1", "align_2", "personality_1", "personality_2"]
    num_features = ["age_dif", "shared_interests"]

    preprocessor = ColumnTransformer(
        transformers=[
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_features),
            ("num", "passthrough", num_features)
        ]
    )

    # === 3. Model pipeline ===
    regressor = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", DecisionTreeRegressor(max_depth=3))
    ])
    regressor.fit(df, scores)

    # === 4. Qt Application ===
    app = QApplication(sys.argv)

    # Load stylesheet
    with open("styles.qss", "r") as f:
        app.setStyleSheet(f.read())

    window = QWidget()
    window.setWindowTitle("💫 Character Compatibility Oracle")
    window.resize(600, 600)

    mainLayout = QVBoxLayout(window)
    mainLayout.setAlignment(Qt.AlignmentFlag.AlignTop)

    title = QLabel("Character Compatibility Oracle")
    title.setObjectName("titleLabel")
    mainLayout.addWidget(title, alignment=Qt.AlignmentFlag.AlignHCenter)

    # Form container
    formCard = QFrame()
    formCard.setObjectName("formCard")
    formLayout = QVBoxLayout()

    labelList = [
        "Character Name",
        "Your Name",
        "Character Age",
        "Your Age",
        "Shared Interests (number)",
        "Character Alignment",
        "Your Alignment",
        "Character Personality",
        "Your Personality",
    ]

    inputList = []
    for label in labelList:
        row = QHBoxLayout()
        lbl = QLabel(label)
        edit = QLineEdit()
        row.addWidget(lbl)
        row.addWidget(edit)
        formLayout.addLayout(row)
        inputList.append(edit)

    formCard.setLayout(formLayout)
    mainLayout.addWidget(formCard)

    # Result section
    resultCard = QFrame()
    resultCard.setObjectName("resultCard")
    resultLayout = QVBoxLayout()
    resultLabel = QLabel("Result will appear here...")
    resultLabel.setObjectName("resultLabel")
    scoreLabel = QLabel("")
    scoreLabel.setObjectName("scoreLabel")
    resultLayout.addWidget(resultLabel, alignment=Qt.AlignmentFlag.AlignHCenter)
    resultLayout.addWidget(scoreLabel, alignment=Qt.AlignmentFlag.AlignHCenter)
    resultCard.setLayout(resultLayout)
    mainLayout.addWidget(resultCard)


    # Animation for result
    resultCard.setGraphicsEffect(None)
    anim = QPropertyAnimation(resultCard, b"windowOpacity")
    anim.setDuration(800)
    anim.setEasingCurve(QEasingCurve.Type.OutCubic)

    # === Helper functions ===
    def mapScore(score: float) -> str:
        if score > 0.9:
            return "💖 A new romance is gonna begin!"
        elif score > 0.8:
            return "💞 Best friends forever <3"
        elif score > 0.6:
            return "😊 Good friends..."
        elif score > 0.5:
            return "🙂 Just regular friends."
        elif score > 0.4:
            return "😒 Silent haters."
        else:
            return "⚔️ Enemies."

    def getCompatibility():
        try:
            vals = [ed.text() for ed in inputList]
            target_char, user_char = vals[0], vals[1]
            age_dif = abs(int(vals[2]) - int(vals[3]))
            shared_interests = int(vals[4])
            target_align, user_align = vals[5], vals[6]
            target_personality, user_personality = vals[7], vals[8]

            new_pair = pd.DataFrame({
                "char1": target_char,
                "char2": user_char,
                "age_dif": age_dif,
                "shared_interests": shared_interests,
                "align_1": target_align,
                "align_2": user_align,
                "personality_1": target_personality,
                "personality_2": user_personality,
            }, index=[0])

            pred_y = regressor.predict(new_pair)[0]
            scoreLabel.setText(f"Match Score: {round(pred_y * 100, 2)}%")
            resultLabel.setText(mapScore(pred_y))

            # Glow animation
            anim.stop()
            resultCard.setWindowOpacity(0.0)
            anim.setStartValue(0.0)
            anim.setEndValue(1.0)
            anim.start()
        except Exception as e:
            resultLabel.setText(f"⚠️ Error: {e}")
            scoreLabel.setText("")

    # Button
    button = QPushButton("✨ Check Compatibility ✨")
    button.clicked.connect(getCompatibility)
    
    shadow_btn = QGraphicsDropShadowEffect()
    shadow_btn.setBlurRadius(20)
    shadow_btn.setOffset(0, 0)
    shadow_btn.setColor(QColor("#4b4b7b"))
    button.setGraphicsEffect(shadow_btn)
    
    mainLayout.addWidget(button, alignment=Qt.AlignmentFlag.AlignHCenter)
    

    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
