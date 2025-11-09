#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File chứa các style CSS cho giao diện hiện đại
"""

def get_main_style():
    """Trả về CSS chính cho toàn bộ ứng dụng"""
    return """
    QMainWindow {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                   stop:0 #667eea, stop:1 #764ba2);
    }
    
    QWidget {
        font-family: 'Segoe UI', Arial, sans-serif;
        color: #333333;
    }
    
    /* Sidebar */
    #sidebar {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    #title {
        font-size: 16px;    /* Giảm từ 18px */
        font-weight: bold;
        color: #4a5568;
        padding: 12px;      /* Giảm từ 15px */
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        color: white;
        border-radius: 10px;
        margin-bottom: 8px;  /* Giảm từ 10px */
    }
    
    #menuButton {
        background: transparent;
        border: 2px solid transparent;
        border-radius: 8px;
        padding: 6px 10px;  /* Giảm từ 8px 12px */
        font-size: 13px;    /* Giảm từ 14px */
        font-weight: 500;
        color: #4a5568;
        text-align: left;
        min-height: 36px;   /* Giảm từ 40px */
    }
    
    #menuButton:hover {
        background: rgba(102, 126, 234, 0.1);
        border-color: rgba(102, 126, 234, 0.3);
        color: #667eea;
    }
    
    #menuButton:checked {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        color: white;
        border-color: #667eea;
    }
    
    #version {
        font-size: 11px;
        color: #a0aec0;
        font-style: italic;
    }
    
    /* Toggle Button */
    #toggleButton {
        background: rgba(102, 126, 234, 0.1);
        border: 1px solid rgba(102, 126, 234, 0.3);
        border-radius: 6px;
        font-size: 12px;
        font-weight: bold;
        color: #667eea;
        text-align: center;
    }
    
    #toggleButton:hover {
        background: rgba(102, 126, 234, 0.2);
        border-color: rgba(102, 126, 234, 0.5);
        color: #5a67d8;
    }
    
    /* Content Area */
    #contentArea {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    /* Page Titles */
    #pageTitle {
        font-size: 28px;
        font-weight: bold;
        color: #2d3748;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 3px solid #667eea;
    }
    
    #welcomeTitle {
        font-size: 32px;
        font-weight: bold;
        color: #2d3748;
        margin-bottom: 30px;
    }
    
    #description {
        font-size: 16px;
        color: #4a5568;
        line-height: 1.6;
        margin-bottom: 40px;
    }
    
    /* Buttons */
    #quickButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border: none;
        border-radius: 12px;
        padding: 15px 25px;
        font-size: 16px;
        font-weight: 600;
        color: white;
        min-width: 200px;
        min-height: 50px;
    }
    
    #quickButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #5a67d8, stop:1 #6b46c1);
    }
    
    #quickButton:pressed {
    }
    
    /* Practice Buttons */
    #practiceButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #48bb78, stop:1 #38a169);
        border: none;
        border-radius: 10px;
        padding: 12px 20px;
        font-size: 14px;
        font-weight: 600;
        color: white;
        min-width: 150px;
    }
    
    #practiceButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #38a169, stop:1 #2f855a);
    }
    
    #practiceButton:disabled {
        background: #e2e8f0;
        color: #a0aec0;
    }
    
    /* Lesson Buttons */
    #lessonButton {
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 12px;
        font-weight: 500;
        color: #4a5568;
        min-height: 32px;
        text-align: left;
        line-height: 1.2;
        margin: 1px 0px;
    }
    
    #lessonButton:hover {
        border-color: #667eea;
        background: rgba(102, 126, 234, 0.08);
        color: #667eea;
    }
    
    #lessonButton:checked {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border-color: #667eea;
        color: white;
    }
    
    #lessonButton:pressed {
    }
    
    /* Text Section container */
    #textSection {
        background: transparent;
        border: none;
    }
    
    /* Text Edit */
    #lessonTextEdit {
        background: rgba(255, 255, 255, 0.95);
        border: 1px solid #e2e8f0;
        border-radius: 10px;
        padding: 10px 12px;
        font-size: 15px;
        font-family: 'Consolas', 'Monaco', monospace;
        line-height: 1.5;
        color: #2d3748;
    }
    
    #lessonTextEdit:focus {
        border-color: #667eea;
    }
    
    /* Input Field */
    #inputField {
        background: rgba(255, 255, 255, 0.95);
        border: 2px solid #e2e8f0;
        border-radius: 12px;
        padding: 15px 20px;
        font-size: 16px;
        font-family: 'Consolas', 'Monaco', monospace;
        color: #2d3748;
        min-height: 50px;
    }
    
    #inputField:focus {
        border-color: #667eea;
        outline: none;
    }
    
    /* Stats Display */
    #statsDisplay {
        background: rgba(255, 255, 255, 0.9);
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 8px;
        font-size: 12px;
        color: #4a5568;
    }
    
    #statLabel {
        font-weight: 600;
        color: #2d3748;
        margin-bottom: 5px;
    }
    
    #statValue {
        font-size: 18px;
        font-weight: bold;
        color: #667eea;
    }
    
    /* Progress Bar */
    QProgressBar {
        border: 2px solid #e2e8f0;
        border-radius: 10px;
        text-align: center;
        font-weight: 600;
        color: #2d3748;
        background: rgba(255, 255, 255, 0.9);
    }
    
    QProgressBar::chunk {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border-radius: 8px;
    }
    
    /* Character highlighting */
    .correct-char {
        background-color: #c6f6d5;
        color: #22543d;
        font-weight: bold;
    }
    
    .incorrect-char {
        background-color: #fed7d7;
        color: #742a2a;
        font-weight: bold;
    }
    
    .current-char {
        background-color: #bee3f8;
        color: #2a4365;
        font-weight: bold;
        border-bottom: 3px solid #3182ce;
    }
    
    /* Practice Header */
    #practiceHeader {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        border: 2px solid rgba(102, 126, 234, 0.2);
    }
    
    #mainTitle {
        font-size: 24px;
        font-weight: bold;
        color: #2d3748;
    }
    
    /* Practice Area */
    #practiceArea {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 12px;
        border: 2px solid rgba(102, 126, 234, 0.2);
    }
    
    /* Lesson Sidebar */
    #lessonSidebar {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 10px;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    /* Practice Content */
    #practiceContent {
        background: transparent;
    }
    
    /* Lesson Info */
    #lessonInfo {
        background: rgba(102, 126, 234, 0.06);
        border-radius: 8px;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    #lessonInfoText {
        font-size: 18px;
        font-weight: 700;
        color: #2d3748;
    }
    
    /* Combined List */
    #combinedList {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 8px;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    #combinedScrollArea {
        background: transparent;
        border: none;
    }
    
    #combinedScrollArea QScrollBar:vertical {
        background: rgba(255, 255, 255, 0.3);
        width: 8px;
        border-radius: 4px;
    }
    
    #combinedScrollArea QScrollBar::handle:vertical {
        background: rgba(102, 126, 234, 0.6);
        border-radius: 4px;
        min-height: 20px;
    }
    
    #combinedScrollArea QScrollBar::handle:vertical:hover {
        background: rgba(102, 126, 234, 0.8);
    }

    /* Tree styles */
    #lessonTree {
        background: rgba(255, 255, 255, 0.95);
        border: 1px solid #e2e8f0;
        border-radius: 8px;
    }
    
    #lessonTree::item {
        padding: 4px 8px;
        margin: 1px 0px;
        border-radius: 6px;
        font-size: 11px;
    }
    
    #lessonTree::item:hover {
        background: rgba(102, 126, 234, 0.06);
        color: #667eea;
    }
    
    #lessonTree::item:selected {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        color: white;
    }
    
    #categoryScrollArea {
        background: transparent;
        border: none;
    }
    
    #categoryScrollArea QScrollBar:vertical {
        background: rgba(255, 255, 255, 0.3);
        width: 6px;
        border-radius: 3px;
    }
    
    #categoryScrollArea QScrollBar::handle:vertical {
        background: rgba(102, 126, 234, 0.6);
        border-radius: 3px;
        min-height: 15px;
    }
    
    #categoryScrollArea QScrollBar::handle:vertical:hover {
        background: rgba(102, 126, 234, 0.8);
    }
    
    /* Category Buttons */
    #categoryButton {
        background: rgba(255, 255, 255, 0.8);
        border: 1px solid #e2e8f0;
        border-radius: 5px;
        padding: 6px 10px;
        font-size: 11px;
        font-weight: 500;
        color: #4a5568;
        min-height: 28px;
        text-align: left;
        line-height: 1.2;
        margin: 1px 0px;
    }
    
    #categoryButton:hover {
        border-color: #667eea;
        background: rgba(102, 126, 234, 0.08);
        color: #667eea;
    }
    
    #categoryButton:checked {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border-color: #667eea;
        color: white;
    }
    
    #categoryButton:pressed {
    }
    
    #progressFrame {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 8px;
        border: 1px solid rgba(102, 126, 234, 0.2);
    }
    
    #lessonLabel {
        font-size: 12px;
        font-weight: 600;
        color: #4a5568;
    }
    
    #lessonCombo {
        background: rgba(255, 255, 255, 0.95);
        border: 2px solid #e2e8f0;
        border-radius: 8px;
        padding: 8px 12px;
        font-size: 13px;
        color: #2d3748;
        min-height: 20px;
    }
    
    #lessonCombo:focus {
        border-color: #667eea;
    }
    
    #lessonCombo:hover {
        border-color: #667eea;
    }
    
    #startButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #48bb78, stop:1 #38a169);
        border: none;
        border-radius: 8px;
        padding: 8px 16px;
        font-size: 13px;
        font-weight: 600;
        color: white;
        min-width: 100px;
    }
    
    #startButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #38a169, stop:1 #2f855a);
    }
    
    #startButton:disabled {
        background: #e2e8f0;
        color: #a0aec0;
    }
    
    #lessonProgressBar {
        border: 1px solid #e2e8f0;
        border-radius: 6px;
        text-align: center;
        font-weight: 600;
        color: #2d3748;
        background: rgba(255, 255, 255, 0.9);
        height: 20px;
    }
    
    #lessonProgressBar::chunk {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border-radius: 5px;
    }
    
    #restartButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #f6ad55, stop:1 #ed8936);
        border: none;
        border-radius: 8px;
        padding: 8px 16px;
        font-size: 13px;
        font-weight: 600;
        color: white;
        min-width: 100px;
    }
    
    #restartButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #ed8936, stop:1 #dd6b20);
    }
    
    #restartButton:disabled {
        background: #e2e8f0;
        color: #a0aec0;
    }
    
    #guideButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border: none;
        border-radius: 8px;
        padding: 8px 16px;
        font-size: 13px;
        font-weight: 600;
        color: white;
        min-width: 100px;
    }
    
    #guideButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #5a67d8, stop:1 #553c9a);
    }
    
    /* Typing practice specific styles */
    #lessonTextEdit {
        background: white;
        border: 2px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        font-family: "Consolas";
        font-size: 42px;
        line-height: 1.5;
        color: #2d3748;
    }

    #inputField {
        background: white;
        border: 2px solid #e2e8f0;
        border-radius: 12px;
        padding: 20px;
        font-family: "Consolas";
        font-size: 42px;
        line-height: 1.5;
        color: #2d3748;
    }
    
    #inputField QScrollBar {
        width: 0px;
        height: 0px;
        background: transparent;
    }

    #inputField:focus {
        border-color: #667eea;
    }

    /* Game specific styles */
    #gameArea {
        background: rgba(255, 255, 255, 0.95);
        border: 2px solid #e2e8f0;
        border-radius: 15px;
        padding: 20px;
        min-height: 300px;
    }
    
    #scoreDisplay {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #f093fb, stop:1 #f5576c);
        border: none;
        border-radius: 10px;
        padding: 10px 15px;
        font-size: 16px;
        font-weight: bold;
        color: white;
    }
    
    /* Placeholder text */
    #placeholder {
        font-size: 16px;
        color: #a0aec0;
        font-style: italic;
        padding: 40px;
    }
    
    #helpText {
        font-size: 14px;
        color: #4a5568;
        line-height: 1.6;
        padding: 20px;
        background: rgba(255, 255, 255, 0.7);
        border-radius: 10px;
        border: 1px solid #e2e8f0;
    }
    
    /* Scrollbar styling */
    QScrollBar:vertical {
        background: rgba(255, 255, 255, 0.3);
        width: 12px;
        border-radius: 6px;
    }
    
    QScrollBar::handle:vertical {
        background: rgba(102, 126, 234, 0.6);
        border-radius: 6px;
        min-height: 20px;
    }
    
    QScrollBar::handle:vertical:hover {
        background: rgba(102, 126, 234, 0.8);
    }
    
    QScrollBar::add-line:vertical,
    QScrollBar::sub-line:vertical {
        height: 0px;
    }
    """


def get_button_style():
    """Trả về style cho các button"""
    return """
    QPushButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-size: 14px;
        font-weight: 600;
        color: white;
        min-height: 20px;
    }
    
    QPushButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #5a67d8, stop:1 #6b46c1);
    }
    
    QPushButton:pressed {
    }
    
    QPushButton:disabled {
        background: #e2e8f0;
        color: #a0aec0;
    }
    """


def get_title_style():
    """Trả về style cho các tiêu đề"""
    return """
    QLabel {
        font-family: 'Segoe UI', Arial, sans-serif;
        color: #2d3748;
    }
    
    .title-large {
        font-size: 24px;
        font-weight: bold;
        color: #2d3748;
        margin-bottom: 15px;
    }
    
    .title-medium {
        font-size: 18px;
        font-weight: 600;
        color: #4a5568;
        margin-bottom: 10px;
    }
    
    .title-small {
        font-size: 14px;
        font-weight: 500;
        color: #718096;
        margin-bottom: 8px;
    }
    
    /* Hand Guide Styles */
    #handGuideSection {
        background: transparent;
        border: none;
    }
    
    #handContainer {
        background: transparent;
        border: none;
    }
    
    #handTitle {
        font-size: 14px;
        font-weight: bold;
        color: #2c3e50;
        margin-bottom: 3px;
    }
    
    /* Hand Guide Toggle Button */
    #handGuideToggleButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                   stop:0 #667eea, stop:1 #764ba2);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 16px;
        font-size: 14px;
        font-weight: bold;
        min-width: 140px;
    }
    
    #handGuideToggleButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                   stop:0 #5a6fd8, stop:1 #6a4190);
    }
    
    #handGuideToggleButton:checked {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                   stop:0 #00b894, stop:1 #00a085);
    }
    
    #handGuideToggleButton:checked:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                   stop:0 #00a085, stop:1 #019267);
    }
    
    /* Typing Guide Toggle Button */
    #toggleGuideButton {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #f093fb, stop:1 #f5576c);
        border: none;
        border-radius: 8px;
        font-size: 12px;
        font-weight: bold;
        color: white;
        text-align: center;
        padding: 8px 12px;
        min-height: 32px;
        margin-bottom: 5px;
    }
    
    #toggleGuideButton:hover {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #e84393, stop:1 #e17055);
        color: white;
    }
    
    #toggleGuideButton:checked {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #00b894, stop:1 #00cec9);
        color: white;
    }
    
    /* Type Selection Buttons */
    #typeButton {
        background: rgba(255, 255, 255, 0.95);
        border: 2px solid #e1e8ed;
        border-radius: 8px;
        font-size: 11px;
        font-weight: 600;
        color: #636e72;
        padding: 6px 12px;
        min-height: 28px;
        min-width: 60px;
    }
    
    #typeButton:hover {
        background: rgba(102, 126, 234, 0.1);
        border-color: #667eea;
        color: #667eea;
    }
    
    #typeButton:checked {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        color: white;
        border-color: #667eea;
        font-weight: bold;
    }
    
    /* Guide Text */
    #guideText {
        font-size: 12px;
        color: #2d3436;
        line-height: 1.6;
        background: rgba(255, 255, 255, 0.98);
        border-radius: 10px;
        padding: 12px;
        border: 1px solid rgba(102, 126, 234, 0.3);
        margin-top: 8px;
    }
    
    #guideText h4 {
        color: #0984e3;
        font-size: 14px;
        font-weight: bold;
        margin-bottom: 8px;
        text-align: center;
    }
    
    #guideText p {
        margin: 4px 0;
    }
    
    #guideText b {
        color: #6c5ce7;
        font-weight: bold;
    }
    
    /* Table styling */
    #guideText table {
        border-collapse: collapse;
        width: 100%;
        margin-top: 8px;
        border-radius: 8px;
        overflow: hidden;
        table-layout: fixed;
    }
    
    #guideText th {
        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                   stop:0 #667eea, stop:1 #764ba2);
        color: white;
        padding: 20px 25px;
        text-align: center;
        font-weight: bold;
        font-size: 11px;
        border: 1px solid #dee2e6;
    }
    
    #guideText td {
        padding: 20px 25px;
        text-align: center;
        border: 1px solid #dee2e6;
        font-size: 12px;
    }
    
    #guideText tr:nth-child(even) {
        background-color: #f8f9fa;
    }
    
    #guideText tr:hover {
        background-color: rgba(102, 126, 234, 0.1);
    }
    
    /* Superscript styling */
    #guideText sup {
        font-size: 10px;
        vertical-align: super;
        color: #666;
        line-height: 0;
    }
    """

