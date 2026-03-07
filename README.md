# Finger Gesture Recognizer 

A **real-time finger gesture recognition system** built using **Python**, **OpenCV**, and **MediaPipe**.  
This project allows you to **draw and erase on a virtual canvas** using hand gestures captured from a webcam.

---

##  Features
- Real-time hand tracking using MediaPipe
- Detect finger gestures:
  -  Index finger up → Draw
  -  Index and Middle up → Erase
- Gesture-based drawing on a virtual canvas
- Easy to extend with new gestures
- Works with a standard webcam

---

##  Tech Stack
- Python 3.x
- OpenCV
- MediaPipe
- NumPy

---

## 📂 Project Structure
finger-gesture-recognizer/
│
├── src/
│ └── main.py # Main script with gesture and drawing logic
├── .gitignore
├── requirements.txt
└── README.md


---

##  Installation

1. Clone the repository:

    git clone https://github.com/YOUR_USERNAME/finger-gesture-recognizer.git

2. Navigate to the project folder:

    cd finger-gesture-recognizer


3. Install dependencies:

    pip install -r requirements.txt

▶️ Usage

Run the main script:

python src/virtual_paint.py


Gestures:

 Index finger up → Draw

 Index and Middle finger up → Erase
 
 Index, Middle and Ring finger → Change Colour

 Middle, Ring and Pinky finger → Erase All 


🔮 Future Improvements

Add color selection gestures✔

Support multiple hands

Improve gesture recognition with ML

Save drawings automatically

 License

This project is open-source and available under the MIT License.


---

###  How to use

1. Copy the entire block above.  
2. Save it in your project folder as `README.md`.  
3. Stage, commit, and push it:

```bash
git add README.md
git commit -m "Add professional README for hand gesture project"
git push
