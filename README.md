# CENG 3511: F1 Racing Game Project with Artificial Intelligence

This project was developed for the CENG 3511: Artificial Intelligence course midterm project. The project includes a 2D racing game built from scratch using the Pygame library and an Artificial Intelligence (AI) agent that learns to play the game.

The AI agent was developed according to the "Option 2: ML Agent" method from the project document. The AI is trained using a "Decision Tree" model with the human player's (myCar) driving data (data.csv) and learns to stay on the track.

## 🤖 Project Architecture (AI Approach)

The project consists of 3 main parts, as a "Roadmap":

1.  **Part 1: EYES (Sensors)**
    * A 3-way (`Left-Front`, `Middle`, `Right-Front`) sensor (`get_sensor_data`) method has been added to the `car.py` class for the AI to "see" the track. These sensors measure the distance to the off-track (grass) color.

2.  **Part 2: TRAINING (Data Collection + Model Creation)**
    * **2a (Data Collection):** "Record Mode" starts when the 'R' key is pressed in the `main.py` file. The sensor data and steering decisions (`'LEFT'`, `'RIGHT'`, `'STRAIGHT'`) from the human player's "clean" (no braking, no grass) driving are saved to the `data.csv` file.
    * **2b (Model Training):** The `train.py` file reads the `data.csv` file using the `pandas` and `scikit-learn` libraries. It trains the data with a `DecisionTreeClassifier` (Decision Tree) and creates a "brain" file named `ai_model.pkl`.

3.  **Part 3: BRAIN (AI Integration)**
    * `main.py` loads this `ai_model.pkl` "brain". The `aiCar` object, instead of listening to the keyboard, uses its "Eyes" every frame, asks its "Brain", and moves according to the decision (the `ai_update` method).

## 🛠️ Setup

As mentioned in the project document, the necessary libraries must be installed for the project to run.

1.  Clone this project (from GitHub).
2.  Open the terminal in the project folder and install the `pygame`, `pandas`, `scikit-learn`, and `joblib` libraries.

## 🚀 Usage

The project has 3 main use scenarios:

### 1. Re-Training the AI (Optional)

If you don't like the AI's driving or want to regenerate the `data.csv` file:

1.  **Delete** the existing `data.csv` and `ai_model.pkl` files in the folder.
2.  Run the game:
    ```bash
    python main.py
    ```
3.  Press the 'R' key to start "Record Mode".
4.  Drive 5-10 "clean" (without mistakes) laps on the track.
5.  Close the game. (A new `data.csv` will be created).
6.  Train the "brain" by running the `train.py` file in the terminal:
    ```bash
    python train.py
    ```
    (A new `ai_model.pkl` will be created).

### 2. Playing the Game (AI vs Player)

When you have a trained `ai_model.pkl` file, you just need to run `main.py` to play the game:

```bash
python main.py