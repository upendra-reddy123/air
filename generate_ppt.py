import os
import sys

# Ensure python-pptx is imported
try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.enum.shapes import MSO_SHAPE
except ImportError:
    print("python-pptx is not installed. Please run: pip install python-pptx")
    sys.exit(1)

def create_presentation(filename="presentation.pptx"):
    prs = Presentation()
    # 16:9 Widescreen sizes
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)
    
    # Premium Modern Theme Colors
    BG_DARK = RGBColor(15, 23, 42)      # Slate 900 (Main slide background)
    BG_CARD = RGBColor(30, 41, 59)      # Slate 800 (Card background)
    BORDER_COLOR = RGBColor(71, 85, 105) # Slate 600 (Card borders)
    
    TEXT_PRIMARY = RGBColor(248, 250, 252) # Slate 50 (Title / Primary text)
    TEXT_MUTED = RGBColor(148, 163, 184)   # Slate 400 (Secondary text)
    
    GOLD = RGBColor(245, 158, 11)       # Amber 500 (Warnings / Highlights)
    SKY_BLUE = RGBColor(56, 189, 248)   # Sky 400 (Metrics / Labels)
    EMERALD = RGBColor(16, 185, 129)    # Emerald 500 (Success indicators)

    def apply_background(slide, color):
        rect = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.33), Inches(7.5)
        )
        rect.fill.solid()
        rect.fill.fore_color.rgb = color
        rect.line.fill.background() # No border
        return rect

    def add_slide_header(slide, num_str, title_str):
        # 1. Slide Number Tag
        num_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.4), Inches(1.5), Inches(0.4))
        tf_n = num_box.text_frame
        p_n = tf_n.paragraphs[0]
        p_n.text = f"{num_str}  /  08"
        p_n.font.size = Pt(12)
        p_n.font.bold = True
        p_n.font.name = 'Segoe UI'
        p_n.font.color.rgb = SKY_BLUE
        
        # 2. Slide Main Title
        title_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.7), Inches(11.83), Inches(0.8))
        tf_t = title_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = title_str.upper()
        p_t.font.size = Pt(28)
        p_t.font.bold = True
        p_t.font.name = 'Segoe UI'
        p_t.font.color.rgb = TEXT_PRIMARY

    def add_dashboard_card(slide, left, top, width, height, title, body_paragraphs, accent_color=SKY_BLUE):
        """Creates a modern rounded card shape with clean margins and aligned text."""
        # Draw background card shape
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = BG_CARD
        card.line.color.rgb = BORDER_COLOR
        card.line.width = Pt(1.5)
        
        # Draw small vertical accent stripe on left of the card
        stripe = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top + Inches(0.25), Inches(0.08), height - Inches(0.5))
        stripe.fill.solid()
        stripe.fill.fore_color.rgb = accent_color
        stripe.line.fill.background()
        
        # Draw text frame on top of card
        txBox = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), width - Inches(0.4), height - Inches(0.4))
        tf = txBox.text_frame
        tf.word_wrap = True
        
        # Title paragraph
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(18)
        p.font.bold = True
        p.font.name = 'Segoe UI'
        p.font.color.rgb = accent_color
        p.space_after = Pt(12)
        
        # Body paragraphs
        for i, text in enumerate(body_paragraphs):
            p_b = tf.add_paragraph() if i > 0 else tf.paragraphs[0] if i == 0 and not title else tf.add_paragraph()
            p_b.text = text
            p_b.font.size = Pt(13)
            p_b.font.name = 'Segoe UI'
            p_b.font.color.rgb = TEXT_PRIMARY if not text.startswith("•") else TEXT_PRIMARY
            p_b.space_after = Pt(8)

    def add_metric_badge(slide, left, top, width, height, value_str, label_str, accent_color=GOLD):
        """Creates a big numeric indicator card for ML metrics."""
        # Draw background card
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = BG_CARD
        card.line.color.rgb = BORDER_COLOR
        card.line.width = Pt(1.5)
        
        # Text Frame
        txBox = slide.shapes.add_textbox(left + Inches(0.1), top + Inches(0.15), width - Inches(0.2), height - Inches(0.3))
        tf = txBox.text_frame
        tf.word_wrap = True
        
        # Value paragraph
        p_val = tf.paragraphs[0]
        p_val.text = value_str
        p_val.alignment = PP_ALIGN.CENTER
        p_val.font.size = Pt(38)
        p_val.font.bold = True
        p_val.font.name = 'Segoe UI'
        p_val.font.color.rgb = accent_color
        p_val.space_after = Pt(4)
        
        # Label paragraph
        p_lbl = tf.add_paragraph()
        p_lbl.text = label_str.upper()
        p_lbl.alignment = PP_ALIGN.CENTER
        p_lbl.font.size = Pt(11)
        p_lbl.font.bold = True
        p_lbl.font.name = 'Segoe UI'
        p_lbl.font.color.rgb = TEXT_MUTED

    # ----------------------------------------------------
    # SLIDE 1: Title Slide (Premium Dark Theme)
    # ----------------------------------------------------
    blank_slide_layout = prs.slide_layouts[6]
    slide1 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide1, BG_DARK)
    
    # Subtle top accent bar
    top_bar = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.33), Inches(0.12))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = GOLD
    top_bar.line.fill.background()
    
    # Title Text Frame
    title_box = slide1.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.83), Inches(3.0))
    tf = title_box.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = "AIR TRAFFIC CONGESTION & DELAY SYSTEM"
    p1.font.size = Pt(42)
    p1.font.bold = True
    p1.font.name = 'Segoe UI'
    p1.font.color.rgb = TEXT_PRIMARY
    p1.space_after = Pt(6)
    
    p2 = tf.add_paragraph()
    p2.text = "A Parametric Machine Learning Approach for Real-time Operational Optimization"
    p2.font.size = Pt(18)
    p2.font.name = 'Segoe UI'
    p2.font.color.rgb = SKY_BLUE
    p2.space_after = Pt(28)
    
    # Info badge row (represented as text)
    p3 = tf.add_paragraph()
    p3.text = "MODELING ENGINE: LINEAR & LOGISTIC REGRESSION  |  UI ENGINE: TKINTER & HTML5"
    p3.font.size = Pt(12)
    p3.font.bold = True
    p3.font.name = 'Segoe UI'
    p3.font.color.rgb = GOLD
    
    # B.Tech viva footer
    viva_box = slide1.shapes.add_textbox(Inches(0.75), Inches(5.8), Inches(11.83), Inches(0.8))
    tf_v = viva_box.text_frame
    p_v = tf_v.paragraphs[0]
    p_v.text = "B.Tech Major Project viva defense presentation  |  External Examiner Panel review"
    p_v.font.size = Pt(13)
    p_v.font.name = 'Segoe UI'
    p_v.font.color.rgb = TEXT_MUTED

    # ----------------------------------------------------
    # SLIDE 2: Objectives (2 Column Cards)
    # ----------------------------------------------------
    slide2 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide2, BG_DARK)
    add_slide_header(slide2, "01", "Project Context & Core Objectives")
    
    # Left Card: The Operational Bottleneck
    add_dashboard_card(
        slide2, Inches(0.75), Inches(1.8), Inches(5.6), Inches(4.7),
        "THE SYSTEM BOTTLENECK",
        [
            "• Operational Bottleneck: Rapid expansion in scheduled commercial flights places severe strain on physical airport infrastructure.",
            "• Financial Loss: Flight delays aggregate into millions of dollars in operational waste, fuel burns, and scheduling penalties.",
            "• Ground Constraints: Static parameters (active runways) must adapt to dynamic parameters (arriving volume, weather) dynamically."
        ],
        GOLD
    )
    
    # Right Card: The Predictive Architecture
    add_dashboard_card(
        slide2, Inches(6.98), Inches(1.8), Inches(5.6), Inches(4.7),
        "THE DECISION ENGINE SOLUTION",
        [
            "• Goal: Develop a dual-mode ML engine running on standardized operational variables.",
            "• Objective 1 (Regression): Estimate absolute queue delays in minutes to allow airlines to buffer schedules.",
            "• Objective 2 (Classification): Classify the overall airport state as Low or High Congestion for general controller alerts.",
            "• Interface: Serve models through desktop Tkinter boards and native client-side web pages."
        ],
        SKY_BLUE
    )

    # ----------------------------------------------------
    # SLIDE 3: System Pipeline Flow (3 Horizontal Cards)
    # ----------------------------------------------------
    slide3 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide3, BG_DARK)
    add_slide_header(slide3, "02", "End-to-End System Pipeline")
    
    card_w = Inches(3.68)
    card_h = Inches(4.7)
    gap = Inches(0.4)
    
    # Card 1: Data Setup
    add_dashboard_card(
        slide3, Inches(0.75), Inches(1.8), card_w, card_h,
        "1. DATA GENERATION",
        [
            "• Simulated Logs: Generates 2,000 logs containing traffic metrics.",
            "• Features Included: Flights per hour, runways, weather condition, peak hours, and days.",
            "• Dynamic Targets: Mathematically embeds delay curves and congestion classifications."
        ],
        SKY_BLUE
    )
    
    # Card 2: ML Pipeline
    add_dashboard_card(
        slide3, Inches(0.75) + card_w + gap, Inches(1.8), card_w, card_h,
        "2. PROCESSING & MODELING",
        [
            "• Processing: Scales continuous variables; encodes categorical fields.",
            "• Models: Fits Linear Regression (Delay) and Logistic Regression (Congestion).",
            "• Serialization: Saves the fitted ColumnTransformer and models in models.pkl."
        ],
        GOLD
    )
    
    # Card 3: Front-End Deployment
    add_dashboard_card(
        slide3, Inches(0.75) + (card_w * 2) + (gap * 2), Inches(1.8), card_w, card_h,
        "3. APPLICATION INTERFACES",
        [
            "• Desktop Interface: Tkinter board loads models.pkl to predict offline.",
            "• Web Dashboard: Interactive glassmorphism website with embedded formulas.",
            "• Portability: Native JS allows client-side computation in microseconds."
        ],
        EMERALD
    )

    # ----------------------------------------------------
    # SLIDE 4: Preprocessing (2 Columns)
    # ----------------------------------------------------
    slide5 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide5, BG_DARK)
    add_slide_header(slide5, "03", "Pipeline Processing & Leakage Control")
    
    add_dashboard_card(
        slide5, Inches(0.75), Inches(1.8), Inches(5.6), Inches(4.7),
        "AUTOMATED PROCESSING PIPELINE",
        [
            "• StandardScaler standardization:",
            "  z = (x - mean) / standard_deviation",
            "  Applied to numerical features to remove scale bias.",
            "• OneHotEncoder encoding:",
            "  Transforms Weather and Day categories into distinct binary columns, preventing arbitrary numeric ranks.",
            "• Encoded Dimensions:",
            "  Transforms 6 input features into a 16-dimensional array."
        ],
        GOLD
    )
    
    add_dashboard_card(
        slide5, Inches(6.98), Inches(1.8), Inches(5.6), Inches(4.7),
        "LEAKAGE PREVENTION SYSTEM",
        [
            "• The Golden Rule: Transformers must not fit on test split.",
            "• Implementation:",
            "  - Preprocessing fits on 80% training split ONLY.",
            "  - The test split (20%) is only transformed.",
            "  - Offline GUI inputs only use transform() to prevent scale leakage.",
            "• Portability:",
            "  The means, scales, and categories are saved in pickle to ensure real-time inputs map to the exact same space."
        ],
        SKY_BLUE
    )

    # ----------------------------------------------------
    # SLIDE 5: Machine Learning Models (2 Columns)
    # ----------------------------------------------------
    slide6 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide6, BG_DARK)
    add_slide_header(slide6, "04", "Machine Learning Mathematical Foundations")
    
    add_dashboard_card(
        slide6, Inches(0.75), Inches(1.8), Inches(5.6), Inches(4.7),
        "LINEAR REGRESSION (CONTINUOUS)",
        [
            "• Target: Predict absolute flight delay (minutes).",
            "• Equation: Delay = b0 + b1*X1 + b2*X2 + ... + bn*Xn",
            "• Preprocessor transforms inputs; coefficients represent the weight of scaled features.",
            "• Loss Function (OLS): Minimizes Mean Squared Error:",
            "  MSE = (1/N) * sum((y_actual - y_predicted)^2)",
            "• Key Advantage: Coefficients are interpretable (e.g. runways reduce delay; weather adds penalty)."
        ],
        SKY_BLUE
    )
    
    add_dashboard_card(
        slide6, Inches(6.98), Inches(1.8), Inches(5.6), Inches(4.7),
        "LOGISTIC REGRESSION (DISCRETE)",
        [
            "• Target: Classify Congestion (0=Low, 1=High).",
            "• Sigmoid Function: Probability(Y=1|X) = 1 / (1 + e^-z)",
            "  where z = b0 + b1*X1 + ... + bn*Xn",
            "• Decision Boundary: Outputs 1 (High) if prob >= 0.50, else 0 (Low).",
            "• Loss Function: Binary Cross-Entropy (Log Loss) optimized via solvers:",
            "  Loss = -sum(y*log(p) + (1-y)*log(1-p))",
            "• Output: Provides class probabilities as well as class labels."
        ],
        GOLD
    )

    # ----------------------------------------------------
    # SLIDE 6: Performance Metrics (Metric Badges Dashboard)
    # ----------------------------------------------------
    slide7 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide7, BG_DARK)
    add_slide_header(slide7, "05", "Model Evaluation & Viva Metrics")
    
    # Section Labels
    lbl_box1 = slide7.shapes.add_textbox(Inches(0.75), Inches(1.8), Inches(5.6), Inches(0.5))
    lbl_box1.text_frame.paragraphs[0].text = "MODEL 1: LINEAR REGRESSION (DELAYS)"
    lbl_box1.text_frame.paragraphs[0].font.bold = True
    lbl_box1.text_frame.paragraphs[0].font.size = Pt(14)
    lbl_box1.text_frame.paragraphs[0].font.color.rgb = SKY_BLUE
    
    lbl_box2 = slide7.shapes.add_textbox(Inches(6.98), Inches(1.8), Inches(5.6), Inches(0.5))
    lbl_box2.text_frame.paragraphs[0].text = "MODEL 2: LOGISTIC REGRESSION (CONGESTION)"
    lbl_box2.text_frame.paragraphs[0].font.bold = True
    lbl_box2.text_frame.paragraphs[0].font.size = Pt(14)
    lbl_box2.text_frame.paragraphs[0].font.color.rgb = GOLD
    
    # Column 1 Metrics (Linear)
    add_metric_badge(slide7, Inches(0.75), Inches(2.4), Inches(2.6), Inches(1.8), "69.83%", "R-squared (R²)", SKY_BLUE)
    add_metric_badge(slide7, Inches(3.75), Inches(2.4), Inches(2.6), Inches(1.8), "11.05", "Mean Absolute Error", SKY_BLUE)
    add_metric_badge(slide7, Inches(0.75), Inches(4.5), Inches(5.6), Inches(1.8), "14.57 MINUTES", "Root Mean Squared Error (RMSE)", TEXT_PRIMARY)
    
    # Column 2 Metrics (Logistic)
    add_metric_badge(slide7, Inches(6.98), Inches(2.4), Inches(2.6), Inches(1.8), "89.50%", "Accuracy", GOLD)
    add_metric_badge(slide7, Inches(9.98), Inches(2.4), Inches(2.6), Inches(1.8), "0.9672", "ROC-AUC Score", GOLD)
    
    add_metric_badge(slide7, Inches(6.98), Inches(4.5), Inches(2.6), Inches(1.8), "94.92%", "Sensitivity (Recall)", EMERALD)
    add_metric_badge(slide7, Inches(9.98), Inches(4.5), Inches(2.6), Inches(1.8), "88.19%", "Precision Score", EMERALD)

    # ----------------------------------------------------
    # SLIDE 7: GUI & Web Deployments (2 Columns)
    # ----------------------------------------------------
    slide8 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide8, BG_DARK)
    add_slide_header(slide8, "06", "Operational Front-End Deployments")
    
    add_dashboard_card(
        slide8, Inches(0.75), Inches(1.8), Inches(5.6), Inches(4.7),
        "INTERFACE A: PYTHON TKINTER DASHBOARD",
        [
            "• Styling: High-contrast, airport FIDS status board layout using dark slate panels.",
            "• Operational Logic:",
            "  - Loads serialized models.pkl on system startup.",
            "  - Restores the ColumnTransformer and regression coefficients.",
            "  - Validates numerical spinbox boundaries.",
            "• Visual Output: Renders estimated delays and flags High Congestion in bold red, Low Congestion in forest green."
        ],
        GOLD
    )
    
    add_dashboard_card(
        slide8, Inches(6.98), Inches(1.8), Inches(5.6), Inches(4.7),
        "INTERFACE B: CLIENT-SIDE WEB DASHBOARD",
        [
            "• Layout: Modern responsive glassmorphic cards using native HTML5 and CSS3 grid architectures.",
            "• Client-side Computation:",
            "  - Model parameters (means, scales, coefficients) were exported to native JavaScript variables.",
            "  - Predictions calculated client-side in microseconds.",
            "• Zero Backend Requirement: Double-click index.html to run instantly on any web browser.",
            "• Viva Section: Slide out flashcard panels for viva reviews."
        ],
        EMERALD
    )

    # ----------------------------------------------------
    # SLIDE 8: Academic Defense Q&A (3 Cards)
    # ----------------------------------------------------
    slide9 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide9, BG_DARK)
    add_slide_header(slide9, "07", "Academic Defense & Viva Prep")
    
    add_dashboard_card(
        slide9, Inches(0.75), Inches(1.8), card_w, card_h,
        "SCALING & PREPROCESSING",
        [
            "Q: Explain how you preprocessed data for scaling.",
            "A: StandardScaler standardizes inputs. Preprocessing must fit ONLY on the training split. Fitting on the entire set leaks validation parameters (mean/std), skewing true metrics."
        ],
        SKY_BLUE
    )
    
    add_dashboard_card(
        slide9, Inches(0.75) + card_w + gap, Inches(1.8), card_w, card_h,
        "MODEL INTERPRETABILITY",
        [
            "Q: Why use linear models instead of neural networks?",
            "A: Airport planners need structural interpretability. Linear coefficients show exact operational scales (e.g. adding 1 active runway reduces flight delay by 17 minutes)."
        ],
        GOLD
    )
    
    # Card 3: Front-End Deployment
    add_dashboard_card(
        slide9, Inches(0.75) + (card_w * 2) + (gap * 2), Inches(1.8), card_w, card_h,
        "THRESHOLD BOUNDARY",
        [
            "Q: How is the binary class (Low/High) determined?",
            "A: Logistic Regression outputs class probability. We set a standard threshold of 0.50. Probability >= 0.50 maps to High Congestion; else, Low."
        ],
        EMERALD
    )

    # ----------------------------------------------------
    # SLIDE 9: Conclusion & Scope (Dark Theme)
    # ----------------------------------------------------
    slide10 = prs.slides.add_slide(blank_slide_layout)
    apply_background(slide10, BG_DARK)
    add_slide_header(slide10, "08", "Project Conclusion & Future Roadmap")
    
    add_dashboard_card(
        slide10, Inches(0.75), Inches(1.8), Inches(5.6), Inches(4.7),
        "CORE SYSTEM ACHIEVEMENTS",
        [
            "• Successful Modeling: Developed highly accurate, interpretable prediction systems fitting OLS and log-loss functions.",
            "• Technical Verification: Verified models on test splits, yielding excellent results (89.5% accuracy, 69.8% R²).",
            "• Multi-Front Deployment: Created desktop GUI dashboards (Python) and client-side simulator pages (HTML/JS)."
        ],
        EMERALD
    )
    
    add_dashboard_card(
        slide10, Inches(6.98), Inches(1.8), Inches(5.6), Inches(4.7),
        "FUTURE SCALING ROADMAP",
        [
            "• Live Data Feeds: Integrate ADSB receiver hardware API pipelines to feed live transponder traffic counts into models.",
            "• Time-Series Forecasting: Apply Recurrent Neural Networks (LSTMs or GRUs) to forecast airport congestion over a rolling 24-hour window.",
            "• Multi-Airport Nodes: Scale features to predict network-wide delay propagations."
        ],
        GOLD
    )

    prs.save(filename)
    print(f"Premium Presentation saved successfully as: {os.path.abspath(filename)}")

if __name__ == "__main__":
    filename = "presentation.pptx"
    try:
        create_presentation(filename)
    except PermissionError:
        filename = "presentation_v2.pptx"
        print(f"Warning: presentation.pptx is locked (likely open in PowerPoint). Saving to fallback: {filename}")
        create_presentation(filename)
