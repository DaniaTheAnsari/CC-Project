DARK_STYLE = """
QWidget {
    color: #e8ecf8;
    font-size: 13px;
    font-family: Segoe UI, Arial, sans-serif;
    background-color: #0f1724;
}

QMainWindow {
    background-color: #0f1724;
}

QFrame#HeaderCard,
QFrame#EditorCard,
QFrame#ResultsCard,
QFrame#TokensCard,
QFrame#SymbolsCard,
QFrame#ErrorsCard {
    background-color: #151f31;
    border: 1px solid #243149;
    border-radius: 18px;
}

QPushButton {
    background-color: #23314a;
    color: #edf2ff;
    border: 1px solid #2f4365;
    border-radius: 12px;
    padding: 10px 16px;
    font-weight: 600;
    min-height: 18px;
}

QPushButton:hover {
    background-color: #2c3f5d;
    border-color: #46658f;
}

QPushButton:pressed {
    background-color: #1f2b40;
}

QPushButton#PrimaryButton {
    background-color: #4f7cff;
    border: 1px solid #4f7cff;
}

QPushButton#PrimaryButton:hover {
    background-color: #658cff;
    border-color: #658cff;
}

QPushButton#SecondaryButton {
    background-color: #243246;
}

QLabel#AppTitle {
    font-size: 30px;
    font-weight: 700;
    color: #f4f7ff;
}

QLabel#AppSubtitle {
    font-size: 13px;
    color: #9aabc6;
}

QLabel#SectionTitle {
    font-size: 16px;
    font-weight: 700;
    color: #f4f7ff;
}

QLabel#SectionHint {
    color: #97a8c2;
}

QLabel#StatLabel {
    color: #8f9eb7;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

QLabel#StatValue {
    color: #f5f8ff;
    font-size: 28px;
    font-weight: 700;
}

QFrame#TokensCard {
    border-left: 4px solid #4f7cff;
}

QFrame#SymbolsCard {
    border-left: 4px solid #2fd38a;
}

QFrame#ErrorsCard {
    border-left: 4px solid #ff6b6b;
}

QTextEdit#CodeEditor,
QTextEdit#ErrorBox,
QTableWidget {
    background-color: #0f1724;
    border: 1px solid #25344d;
    border-radius: 14px;
    selection-background-color: #4f7cff;
    selection-color: #ffffff;
}

QTextEdit#CodeEditor {
    padding: 12px;
    font-family: Consolas, "Cascadia Mono", "Courier New", monospace;
    font-size: 13px;
}

QTextEdit {
    background-color: #0f1724;
    border: 1px solid #25344d;
    border-radius: 14px;
    padding: 10px;
}

QTableWidget {
    gridline-color: #243149;
    alternate-background-color: #132033;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #223149;
}

QHeaderView::section {
    background-color: #182235;
    color: #b9c8e3;
    padding: 10px 8px;
    border: none;
    border-bottom: 1px solid #25344d;
    font-weight: 600;
}

QTabWidget::pane {
    border: 1px solid #25344d;
    border-radius: 14px;
    top: -1px;
    background-color: #0f1724;
}

QTabBar::tab {
    background-color: #172235;
    color: #aebdd6;
    padding: 10px 16px;
    border: 1px solid #25344d;
    border-bottom: none;
    border-top-left-radius: 10px;
    border-top-right-radius: 10px;
    margin-right: 6px;
}

QTabBar::tab:selected {
    background-color: #25354e;
    color: #f5f8ff;
}

QSplitter::handle {
    background-color: #243149;
    width: 2px;
}

QGroupBox {
    border: 1px solid #25344d;
    border-radius: 12px;
    margin-top: 12px;
    padding-top: 10px;
}

QGroupBox::title {
    color: #9fb1cc;
    subcontrol-origin: margin;
    left: 12px;
    padding: 0 6px;
}
"""