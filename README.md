# 🎵 Song Renamer

A simple Python-based tool to batch rename audio files using their metadata tags.

---

## 💡 Description

This program's interface was originally designed using **Qt Designer**, and after converting the `.ui` file to a `.py` file, the rest of the coding was completed manually.

---

## ⚙️ How Does It Work?

1. Click the **"Browse"** button to open a folder selection dialog.
2. Choose your **rename format** from the **dropdown menu** on the left.
   - The renaming is done from **left to right** based on your selection.
   - The original **audio file format remains unchanged**.
   - Example: Choosing `"Title, Artist"` results in filenames like:
     ```
     SongTitle ArtistName.mp3
     ```
3. In the section labeled **"Between Names"**, choose what character should be placed between words:
   - **Space**
   - **Comma**
   - **Underscore**

4. Click **"Start Rename"** to begin the renaming process.

---

## ⚠️ Important Notes

- This program **only** uses the **metadata tags** (`title`, `artist`, `album`) embedded in audio files.
- If those tags are **empty or missing**, the file will **not be renamed**.
- The program does **not modify the audio content** in any way.
- The developer holds **no responsibility** for file loss or damage.

---

## 🔒 Recommendation

> Before using the program on your original files,  
> **make a copy** of your music folder and test the program on the copied version.  
> If the results meet your expectations, then proceed with your original files.

---

## 📦 Requirements

This source code is written in **Python** and requires the following libraries:

```bash
pip install PyQt6 mutagen
```

---

🚫 Updates
There will most likely be no future updates for this program.

---

