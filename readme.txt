Phishing URL Detection Using Machine Learning (Desktop Application)

This project is a machine learning-based desktop application designed to detect whether a given URL is phishing or legitimate. It combines AI-based prediction with real-world threat intelligence to provide accurate and explainable results through a modern graphical user interface.

🚀 Project Overview
The application allows users to input any website URL and instantly receive a security analysis. It uses a trained Random Forest model to classify URLs based on multiple structural and statistical features. To enhance reliability, the system also integrates the Google Safe Browsing API, which checks the URL against a live global blacklist of malicious websites.

This hybrid approach ensures both:
*Offline capability (ML model)
*Real-time verification (API)

🧠 Core Features
Machine Learning Detection
*Trained model predicts phishing vs legitimate URLs
*Works offline and provides fast results

Feature-Based Analysis (Explainable AI)
*URL length
*Number of dots and hyphens
*Digit count
*Subdomains
*Entropy (randomness)
*IP address usage
*Each feature is explained clearly as safe or suspicious

Real-Time Threat Intelligence
*Integration with Google Safe Browsing API
*Detects known phishing and malicious URLs
*Can override ML prediction if a real threat is found

Modern Desktop UI (PyQt)
*Clean, centered, professional design
*Gradient background with glass-style layout
*Interactive and responsive interface

User Experience Enhancements
*Auto-correction of URLs (adds https:// if missing)
*Animated loading indicator
*Clear result display (SAFE / PHISHING)
*Structured and readable report

🧩 System Architecture
User Input → Feature Extraction → ML Model Prediction → API Verification → Final Result + Explanation

⚙️ Technologies Used
*Python
*Scikit-learn (Machine Learning)
*PyQt5 (GUI Development)
*Requests (API integration)
*Google Safe Browsing API

🎯 Key Highlights
*Hybrid detection system (ML + API)
*Explainable AI output (not black-box)
*Professional desktop application (.exe)
*Real-world applicability
*Clean and user-friendly interface

🏆 Conclusion
This project demonstrates a practical cybersecurity solution by combining machine learning with real-time threat intelligence. It not only detects phishing URLs but also explains why a URL is considered unsafe, making it both educational and functional.
