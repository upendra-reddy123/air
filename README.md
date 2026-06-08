# Air Traffic Congestion Prediction System

A complete, production-ready Machine Learning system built with **Python**, **Pandas**, **NumPy**, **Scikit-Learn**, and **Tkinter (GUI)**. This system predicts flight delays (in minutes) and classifies overall airport congestion level (Low/High) based on simulated operational parameters (e.g., flight counts, weather, active runways, peak hours).

## Project Structure
```text
AirTrafficCongestion/
│
├── dataset.csv                 # Generated synthetic flight logs (2,000 samples)
├── dataset_generator.py        # Generates structured synthetic operational data
├── train_model.py              # Preprocesses features, trains and evaluates models
├── congestion_predictor.py     # Clean, professional aviation-themed Tkinter GUI dashboard
├── models.pkl                  # Serialized preprocessing assets and trained models
├── presentation.pptx           # Widescreen slide presentation deck
├── presentation_v2.pptx        # Premium card-based widescreen viva slide deck (use this!)
├── generate_ppt.py             # Python script generating the PowerPoint slides
├── website/                    # Static landing page & real-time simulation website
│   ├── index.html              # HTML structure with modern UI and Viva hub
│   ├── style.css               # Styling layout with glassmorphic cards
│   └── script.js               # Javascript executing real-time ML equations in the browser
└── README.md                   # This instruction and academic documentation
```


---

## 🛠️ Step-by-Step Execution Guide in VSCode

Follow these exact steps to run the project on your local machine using Visual Studio Code (VSCode).

### Step 1: Open the Project Directory in VSCode
1. Launch **Visual Studio Code**.
2. Go to `File` > `Open Folder...` (or press `Ctrl+K Ctrl+O`).
3. Select the folder where your project is stored:
   `C:\Users\aupen\.gemini\antigravity\scratch\AirTrafficCongestion`

### Step 2: Set Up a Python Virtual Environment (Optional but Recommended)
1. Open the VSCode Integrated Terminal (`Ctrl + ~` or `Terminal` > `New Terminal`).
2. Run the following command to create a virtual environment named `venv`:
   ```powershell
   python -m venv venv
   ```
3. Activate the virtual environment:
   * **Windows PowerShell**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   * **Windows Command Prompt (CMD)**:
     ```cmd
     .\venv\Scripts\activate.bat
     ```

### Step 3: Install Required Dependencies
Run the command below in your active terminal to install the correct packages:
```powershell
pip install pandas numpy scikit-learn
```
*(Note: `tkinter` is built into Python's standard library and does not require a separate installation.)*

### Step 4: Run the Scripts in Order

1. **Step 4A: Generate the Dataset**
   Run the dataset generator to create `dataset.csv`:
   ```powershell
   python dataset_generator.py
   ```
   *You will see terminal output confirming generation and saving of the dataset.*

2. **Step 4B: Train the Machine Learning Models**
   Run the trainer script to preprocess the data, train the models, and output performance metrics:
   ```powershell
   python train_model.py
   ```
   *This saves the model files as `models.pkl` and outputs standard evaluation metrics (MSE, MAE, R², Accuracy, Precision, F1-Score).*

3. **Step 4C: Launch the GUI Application Dashboard**
   Launch the desktop dashboard:
   ```powershell
   python congestion_predictor.py
   ```
   *A dark-navy themed Tkinter flight status dashboard will open. Enter values and click **Calculate Predictions** to see predictions in real-time.*

4. **Step 4D: Open the Interactive Website Simulator (HTML)**
   Double-click the `index.html` file inside the `website/` directory (or open it with Live Server in VSCode) to open the interactive webpage in any browser.
   *This features a premium glassmorphic calculator implementing the trained model math directly, along with visual cards and an interactive B.Tech Viva hub.*

---

## 🎓 Mathematical & Machine Learning Explanation (For B.Tech Viva)

This section provides the theoretical background required to defend this project during an academic viva-voce examination.

### 1. Data Preprocessing Pipelines
- **Standard Scaling**: Applied to numerical features ($X_{\text{num}}$). It transforms data to have a mean of 0 and a standard deviation of 1, preventing features with larger scales (like flights per hour) from dominating models:
  $$z = \frac{x - \mu}{\sigma}$$
- **One-Hot Encoding**: Applied to categorical features (Weather, Day of Week). It creates binary columns for each unique category, allowing distance-based and coefficient-based models to compute mathematical relations.

### 2. Linear Regression (Delay Prediction)
- **Objective**: Predicts a continuous variable (Predicted Delay in minutes).
- **Hypothesis Equation**:
  $$\hat{y}_{\text{delay}} = \beta_0 + \beta_1 X_1 + \beta_2 X_2 + \dots + \beta_n X_n$$
  Where $\beta_0$ is the intercept, $\beta_i$ are the learned weights (coefficients), and $X_i$ are features.
- **Loss Function**: Ordinary Least Squares (OLS) minimizes the sum of squared residuals:
  $$L_{\text{MSE}} = \frac{1}{m} \sum_{i=1}^{m} (y^{(i)} - \hat{y}^{(i)})^2$$

### 3. Logistic Regression (Congestion Classification)
- **Objective**: Classifies the airport congestion level into a discrete category: **Low (0)** or **High (1)**.
- **Sigmoid Activation Function**: Maps continuous outputs to probabilities between 0 and 1:
  $$\sigma(z) = \frac{1}{1 + e^{-z}}$$
  Where $z = \beta_0 + \beta^T X$.
- **Decision Boundary**:
  $$\text{Congestion Level} = \begin{cases} 1 \ (\text{High}) & \text{if } P(Y=1|X) \ge 0.50 \\ 0 \ (\text{Low}) & \text{if } P(Y=1|X) < 0.50 \end{cases}$$
- **Loss Function**: Binary Cross-Entropy (Log Loss):
  $$L_{\text{LogLoss}} = -\frac{1}{m} \sum_{i=1}^{m} \left[ y^{(i)} \log(\hat{p}^{(i)}) + (1 - y^{(i)}) \log(1 - \hat{p}^{(i)}) \right]$$

---

## 📊 Model Evaluation Metrics & Actual Results

Here is a summary of the actual evaluation metrics generated by the training run:

### Linear Regression Metrics (Delay Prediction Target)
- **Mean Absolute Error (MAE)**: Measures the average magnitude of prediction errors in minutes.
  * *Actual Result: **11.05 minutes*** (Average prediction is within 11.05 mins of true value).
- **Root Mean Squared Error (RMSE)**: Penalizes larger outliers more heavily.
  * *Actual Result: **14.57 minutes***.
- **R-squared ($R^2$)**: The proportion of variance in the target variable explained by features.
  * *Actual Result: **0.6983 (69.83%)*** (Strong fit, explaining ~70% of delays).

### Logistic Regression Metrics (Congestion Status Target)
- **Accuracy**: Overall proportion of correctly predicted classes.
  * *Actual Result: **89.50%***.
- **Precision**: Proportion of predicted "High Congestion" cases that were actually High.
  * *Actual Result: **0.8819 (88.19%)***.
- **Recall (Sensitivity)**: Proportion of actual "High Congestion" cases correctly identified.
  * *Actual Result: **0.9492 (94.92%)***.
- **F1-Score**: Harmonic mean of Precision and Recall.
  * *Actual Result: **0.9143 (91.43%)***.
- **ROC-AUC Score**: Ability of the model to distinguish classes.
  * *Actual Result: **0.9672 (96.72%)*** (Exceptional separation capability).

---

## 💬 Sample Viva Questions & Suggested Answers

**Q1: Why did you choose Linear Regression for delay and Logistic Regression for congestion level?**
* **Answer**: Flight delay in minutes is a continuous numeric value, which requires a regression model like Linear Regression. Congestion level (Low/High) is a discrete binary classification target, which requires a classification algorithm like Logistic Regression that outputs class probabilities using the Sigmoid function.

**Q2: Since you didn't use `joblib` (as per system guidelines), how did you save your ML assets?**
* **Answer**: I used Python's built-in `pickle` module. I packed the trained models, the scaling components (`StandardScaler`), and the categorical encoders (`OneHotEncoder`) into a single Python dictionary and dumped it to `models.pkl`. The GUI application loads this file and unpacks all components to perform real-time predictions.

**Q3: How does your GUI avoid "data leakage" during real-time predictions?**
* **Answer**: During training, we only fit our scaling and encoding parameters (`StandardScaler` and `OneHotEncoder`) on the training dataset. We save these preprocessors. In the GUI, we reload them and call `.transform()` (not `.fit_transform()`) on the user's inputs. This ensures that the online inputs are scaled and encoded in the exact same mathematical space as the training data, avoiding scaling mismatch and data leakage.

**Q4: Explain the importance of the ROC-AUC score of 0.9672 in your Logistic Regression model.**
* **Answer**: The ROC (Receiver Operating Characteristic) curve plots the True Positive Rate against the False Positive Rate at different threshold levels. The Area Under the Curve (AUC) measures the model's discriminative ability. An AUC of 0.9672 means there is a 96.72% probability that the model will correctly rank a randomly selected high-congestion hour higher than a low-congestion hour. It indicates a highly reliable classification model.
