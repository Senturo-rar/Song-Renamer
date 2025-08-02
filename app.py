import os
from PyQt6 import QtCore, QtWidgets
from mutagen.easyid3 import EasyID3
from mutagen.flac import FLAC
from mutagen.oggvorbis import OggVorbis
from mutagen.mp4 import MP4
from mutagen.asf import ASF
from mutagen.aiff import AIFF
from mutagen.wavpack import WavPack

class SongRenamer(QtWidgets.QMainWindow):
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Song Renamer")
        self.setGeometry(100, 100, 660, 480)
        # to make the window non-resizable
        self.setFixedSize(self.width(), self.height())
        # path folder
        self.folder_line = QtWidgets.QLineEdit(self)
        self.folder_line.setGeometry(20, 20, 500, 30)
        self.folder_line.setReadOnly(True)
        self.browse_button = QtWidgets.QPushButton("Browse", self)
        self.browse_button.setGeometry(530, 20, 70, 30)
        self.browse_button.clicked.connect(self.browse_folder)
        # type combo ( dropdown menu )
        self.rename_type_combo = QtWidgets.QComboBox(self)
        self.rename_type_combo.setGeometry(20, 80, 220, 30)
        self.rename_type_combo.addItem("Select Rename Type")  
        self.rename_type_combo.addItem("Title, Artist")      
        self.rename_type_combo.addItem("Artist, Title")     
        self.rename_type_combo.addItem("Album, Title")     
        self.rename_type_combo.addItem("Title, Album")      
        self.rename_type_combo.currentIndexChanged.connect(self.rename_type_changed)
        # buttons for between ( what should be placed between the words )
        self.label_sep = QtWidgets.QLabel("Between Names:", self)
        self.label_sep.setGeometry(270, 80, 120, 30)
        self.space_radio = QtWidgets.QRadioButton("Space", self)
        self.space_radio.setGeometry(400, 80, 70, 30)
        self.space_radio.setChecked(True)
        self.space_radio.toggled.connect(self.separator_changed)
        self.underline_radio = QtWidgets.QRadioButton("Underline", self)
        self.underline_radio.setGeometry(480, 80, 90, 30)
        self.underline_radio.toggled.connect(self.separator_changed)
        self.comma_radio = QtWidgets.QRadioButton("Comma", self)
        self.comma_radio.setGeometry(580, 80, 70, 30)
        self.comma_radio.toggled.connect(self.separator_changed)
        # rename button
        self.start_button = QtWidgets.QPushButton("Start Rename", self)
        self.start_button.setGeometry(20, 130, 620, 40)
        self.start_button.clicked.connect(self.start_rename)
        # log
        self.log_browser = QtWidgets.QTextBrowser(self)
        self.log_browser.setGeometry(20, 190, 620, 260)
        # hint
        self.hint_button = QtWidgets.QPushButton("Hint", self)
        self.hint_button.setGeometry(610, 20, 40, 30)
        self.hint_button.clicked.connect(self.show_hint)
        # var
        self.selected_separator = " "

    def log(self, msg):
        self.log_browser.append(msg)

    def browse_folder(self):
        folder = QtWidgets.QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            self.folder_line.setText(folder)
            self.log(f"Folder selected: {folder}")
        else:
            self.log("Folder selection canceled.")

    def rename_type_changed(self, index):
        if index == 0:
            self.log("Rename type not selected.")
        else:
            self.log(f"Rename type selected: {self.rename_type_combo.currentText()}")

    def separator_changed(self, checked):
        if not checked:
            return  

        sender = self.sender()
        if sender == self.space_radio:
            self.selected_separator = " "
        elif sender == self.underline_radio:
            self.selected_separator = "_"
        elif sender == self.comma_radio:
            self.selected_separator = ","

        self.log(f"Separator selected: {sender.text()}")

    def clean_filename(self, name):
        invalid_chars = r'\/:*?"<>|'
        for char in invalid_chars:
            name = name.replace(char, '')
        return name.strip()

    def get_tags(self, file_path, ext):

        try:
            if ext == '.mp3':
                audio = EasyID3(file_path)
                title = audio.get("title", [None])[0]
                artist = audio.get("artist", [None])[0]
                album = audio.get("album", [None])[0]
            elif ext == '.flac':
                audio = FLAC(file_path)
                title = audio.get("title", [None])[0]
                artist = audio.get("artist", [None])[0]
                album = audio.get("album", [None])[0]
            elif ext == '.ogg':
                audio = OggVorbis(file_path)
                title = audio.get("title", [None])[0]
                artist = audio.get("artist", [None])[0]
                album = audio.get("album", [None])[0]
            elif ext in ['.m4a', '.mp4']:
                audio = MP4(file_path)
                title = audio.tags.get('\xa9nam', [None])[0]
                artist = audio.tags.get('\xa9ART', [None])[0]
                album = audio.tags.get('\xa9alb', [None])[0]
            elif ext == '.wma':
                audio = ASF(file_path)
                title = audio.tags.get('Title', [None])[0]
                artist = audio.tags.get('Author', [None])[0]
                album = audio.tags.get('WM/AlbumTitle', [None])[0]
            elif ext == '.aiff':
                audio = AIFF(file_path)
                title = audio.get("title", [None])[0]
                artist = audio.get("artist", [None])[0]
                album = audio.get("album", [None])[0]
            elif ext == '.wv':
                audio = WavPack(file_path)
                title = audio.get("title", [None])[0]
                artist = audio.get("artist", [None])[0]
                album = audio.get("album", [None])[0]
            else:
                return None
            return {"title": title, "artist": artist, "album": album}
        except Exception as e:
            self.log(f"Error reading tags for {file_path}: {e}")
            return None

    def start_rename(self):
        folder = self.folder_line.text().strip()
        if not folder or not os.path.isdir(folder):
            self.log("Error: Invalid folder path.")
            return

        if self.rename_type_combo.currentIndex() == 0:
            self.log("Error: Please select a rename type.")
            return

        supported_exts = ['.mp3', '.flac', '.ogg', '.m4a', '.mp4', '.wma', '.aiff', '.wv']

        files = [f for f in os.listdir(folder)
                 if os.path.isfile(os.path.join(folder, f)) and os.path.splitext(f)[1].lower() in supported_exts]

        if not files:
            self.log("No audio files found in the selected folder.")
            return

        self.log(f"Found {len(files)} audio files. Starting rename...")

        rename_map = {
            1: ["title", "artist"],
            2: ["artist", "title"],
            3: ["album", "title"],
            4: ["title", "album"],
        }

        order = rename_map.get(self.rename_type_combo.currentIndex(), None)
        if not order:
            self.log("Unknown Rename Type Selected.")
            return

        for filename in files:
            ext = os.path.splitext(filename)[1].lower()
            full_path = os.path.join(folder, filename)

            tags = self.get_tags(full_path, ext)
            if not tags:
                self.log(f"Skipping {filename}: no tags found or error.")
                continue

            parts = []
            for tag_key in order:
                val = tags.get(tag_key)
                if val is None:
                    val = ""
                parts.append(val)

            # remove empty parts
            parts = [p for p in parts if p.strip() != ""]

            if not parts:
                self.log(f"Skipping {filename}: tags for selected rename type are empty.")
                continue

            new_name_core = self.selected_separator.join(parts)
            new_name_core = self.clean_filename(new_name_core)

            new_name = new_name_core + ext
            new_path = os.path.join(folder, new_name)

            if new_name == filename:
                self.log(f"Skipped renaming {filename} because new name is the same.")
                continue

            # already exists
            if os.path.exists(new_path):
                self.log(f"Error: target filename {new_name} already exists. Skipping {filename}.")
                continue

            try:
                os.rename(full_path, new_path)
                self.log(f"Renamed: {filename} → {new_name}")
            except Exception as e:
                self.log(f"Error renaming {filename}: {e}")

        self.log("Renaming complete.")

    def show_hint(self):
        hint_text = (
            "App Supports Many Audio Formats.\n"
            "Some Characters Cannot be Used in File Names on Windows (Such as \/:*?<>|)\nSo the Program Removes Them Automatically.\n\n"
            "How to Use:\n"
            "1. Click Browse and Select Your Folder.\n"
            "2. Choose Rename Type (order).\n"
            "3. Select What Should be Between Names.\n"
            "4. Click Start Rename to Rename Files.\n"
            "5. You Can See What Happened in the Log Below."
        )
        QtWidgets.QMessageBox.information(self, "Hint", hint_text)


if __name__ == "__main__":
    import sys

    app = QtWidgets.QApplication(sys.argv)
    window = SongRenamer()
    window.show()
    sys.exit(app.exec())
