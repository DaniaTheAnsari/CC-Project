from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QAbstractItemView,
    QFileDialog,
    QFrame,
    QHeaderView,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
)

from lexer.tokenizer import generate_tokens
from lexer.symbol_table import build_symbol_table
from lexer.error_detector import detect_errors
from gui.styles import DARK_STYLE


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("LexiScan | Lexical Analyzer")

        self.resize(1440, 900)

        self.setStyleSheet(DARK_STYLE)

        self.setup_ui()

    def setup_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        root_layout = QVBoxLayout(central)
        root_layout.setContentsMargins(24, 24, 24, 24)
        root_layout.setSpacing(18)

        header = QFrame()
        header.setObjectName("HeaderCard")
        header_layout = QHBoxLayout(header)
        header_layout.setContentsMargins(20, 18, 20, 18)
        header_layout.setSpacing(18)

        title_block = QVBoxLayout()
        title_label = QLabel("LexiScan")
        title_label.setObjectName("AppTitle")
        title_block.addWidget(title_label)

        header_actions = QHBoxLayout()
        header_actions.setSpacing(12)

        self.open_btn = QPushButton("Open File")
        self.open_btn.setObjectName("SecondaryButton")
        self.clear_btn = QPushButton("Clear")
        self.clear_btn.setObjectName("SecondaryButton")
        self.analyze_btn = QPushButton("Analyze Code")
        self.analyze_btn.setObjectName("PrimaryButton")
        header_actions.addWidget(self.open_btn)
        header_actions.addWidget(self.clear_btn)
        header_actions.addWidget(self.analyze_btn)

        header_layout.addLayout(title_block, 1)
        header_layout.addLayout(header_actions)

        stats_row = QHBoxLayout()
        stats_row.setSpacing(14)
        self.tokens_card, self.total_tokens = self.create_stat_card("Tokens", "0", "TokensCard")
        self.symbols_card, self.total_symbols = self.create_stat_card("Identifiers", "0", "SymbolsCard")
        self.errors_card, self.total_errors = self.create_stat_card("Errors", "0", "ErrorsCard")
        stats_row.addWidget(self.tokens_card)
        stats_row.addWidget(self.symbols_card)
        stats_row.addWidget(self.errors_card)

        workspace = QSplitter(Qt.Horizontal)
        workspace.setChildrenCollapsible(False)

        editor_card = QFrame()
        editor_card.setObjectName("EditorCard")
        editor_layout = QVBoxLayout(editor_card)
        editor_layout.setContentsMargins(18, 18, 18, 18)
        editor_layout.setSpacing(12)

        editor_header = QLabel("Source Editor")
        editor_header.setObjectName("SectionTitle")
        editor_hint = QLabel(
            "Paste code here or open a Python file to inspect its tokens, symbols, and lexical issues."
        )
        editor_hint.setObjectName("SectionHint")
        editor_hint.setWordWrap(True)

        self.editor = QTextEdit()
        self.editor.setObjectName("CodeEditor")
        self.editor.setPlaceholderText("Write Python code here...")
        self.editor.setLineWrapMode(QTextEdit.NoWrap)

        editor_layout.addWidget(editor_header)
        editor_layout.addWidget(editor_hint)
        editor_layout.addWidget(self.editor, 1)

        results_card = QFrame()
        results_card.setObjectName("ResultsCard")
        results_layout = QVBoxLayout(results_card)
        results_layout.setContentsMargins(18, 18, 18, 18)
        results_layout.setSpacing(12)

        results_header = QLabel("Analysis Results")
        results_header.setObjectName("SectionTitle")
        results_hint = QLabel("Results are organized into tabs for quick review and comparison.")
        results_hint.setObjectName("SectionHint")
        results_hint.setWordWrap(True)

        self.results_tabs = QTabWidget()
        self.results_tabs.setObjectName("ResultsTabs")

        token_tab = QWidget()
        token_layout = QVBoxLayout(token_tab)
        token_layout.setContentsMargins(0, 0, 0, 0)
        self.token_table = QTableWidget()
        self.token_table.setColumnCount(3)
        self.token_table.setHorizontalHeaderLabels(["Lexeme", "Token Type", "Line"])
        self.prepare_table(self.token_table)
        token_layout.addWidget(self.token_table)

        symbol_tab = QWidget()
        symbol_layout = QVBoxLayout(symbol_tab)
        symbol_layout.setContentsMargins(0, 0, 0, 0)
        self.symbol_table = QTableWidget()
        self.symbol_table.setColumnCount(2)
        self.symbol_table.setHorizontalHeaderLabels(["Identifier", "Line"])
        self.prepare_table(self.symbol_table)
        symbol_layout.addWidget(self.symbol_table)

        error_tab = QWidget()
        error_layout = QVBoxLayout(error_tab)
        error_layout.setContentsMargins(0, 0, 0, 0)
        self.error_box = QTextEdit()
        self.error_box.setReadOnly(True)
        self.error_box.setObjectName("ErrorBox")
        self.error_box.setPlaceholderText("Detected lexical errors will appear here.")
        error_layout.addWidget(self.error_box)

        self.results_tabs.addTab(token_tab, "Token Stream")
        self.results_tabs.addTab(symbol_tab, "Symbol Table")
        self.results_tabs.addTab(error_tab, "Lexical Errors")

        results_layout.addWidget(results_header)
        results_layout.addWidget(results_hint)
        results_layout.addWidget(self.results_tabs, 1)

        workspace.addWidget(editor_card)
        workspace.addWidget(results_card)
        workspace.setStretchFactor(0, 3)
        workspace.setStretchFactor(1, 2)

        root_layout.addWidget(header)
        root_layout.addLayout(stats_row)
        root_layout.addWidget(workspace, 1)

        self.open_btn.clicked.connect(
            self.open_file
        )

        self.analyze_btn.clicked.connect(
            self.analyze_code
        )

        self.clear_btn.clicked.connect(
            self.clear_workspace
        )

    def open_file(self):

        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open File",
            "",
            "Python Files (*.py)"
        )

        if path:

            with open(
                path,
                "r",
                encoding="utf-8"
            ) as file:

                self.editor.setText(
                    file.read()
                )

    def create_stat_card(self, label_text, value_text, object_name):

        card = QFrame()
        card.setObjectName(object_name)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(16, 14, 16, 14)
        card_layout.setSpacing(6)

        label = QLabel(label_text)
        label.setObjectName("StatLabel")

        value = QLabel(value_text)
        value.setObjectName("StatValue")

        card_layout.addWidget(label)
        card_layout.addWidget(value)

        return card, value

    def clear_workspace(self):

        self.editor.clear()
        self.token_table.clearContents()
        self.token_table.setRowCount(0)
        self.symbol_table.clearContents()
        self.symbol_table.setRowCount(0)
        self.error_box.clear()
        self.error_box.setPlaceholderText(
            "Detected lexical errors will appear here."
        )
        self.total_tokens.setText("0")
        self.total_symbols.setText("0")
        self.total_errors.setText("0")
        self.results_tabs.setCurrentIndex(0)

    def prepare_table(self, table):

        table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        table.setSelectionBehavior(QAbstractItemView.SelectRows)
        table.setSelectionMode(QAbstractItemView.SingleSelection)
        table.setAlternatingRowColors(True)
        table.setShowGrid(False)
        table.verticalHeader().setVisible(False)
        table.horizontalHeader().setStretchLastSection(True)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        table.horizontalHeader().setDefaultAlignment(Qt.AlignLeft | Qt.AlignVCenter)

    def analyze_code(self):

        code = self.editor.toPlainText()

        tokens = generate_tokens(code)

        symbols = build_symbol_table(tokens)

        errors = detect_errors(code)

        self.populate_tokens(tokens)

        self.populate_symbols(symbols)

        self.populate_errors(errors)

        self.total_tokens.setText(f"{len(tokens)}")

        self.total_symbols.setText(f"{len(symbols)}")

        self.total_errors.setText(f"{len(errors)}")

        QMessageBox.information(
            self,
            "Completed",
            "Lexical Analysis Finished"
        )

    def populate_tokens(self, tokens):

        self.token_table.setRowCount(
            len(tokens)
        )

        for row, token in enumerate(tokens):

            self.token_table.setItem(
                row,
                0,
                QTableWidgetItem(
                    token["value"]
                )
            )

            self.token_table.setItem(
                row,
                1,
                QTableWidgetItem(
                    token["type"]
                )
            )

            self.token_table.setItem(
                row,
                2,
                QTableWidgetItem(
                    str(token["line"])
                )
            )

    def populate_symbols(self, symbols):

        self.symbol_table.setRowCount(
            len(symbols)
        )

        for row, symbol in enumerate(symbols):

            self.symbol_table.setItem(
                row,
                0,
                QTableWidgetItem(
                    symbol["identifier"]
                )
            )

            self.symbol_table.setItem(
                row,
                1,
                QTableWidgetItem(
                    str(symbol["line"])
                )
            )

    def populate_errors(self, errors):

        self.error_box.clear()

        if not errors:

            self.error_box.append(
                "No lexical errors found."
            )

        else:

            self.error_box.setPlainText(
                "\n".join(
                    f"- {error}" for error in errors
                )
            )