# Sioyek extension for Obsidian

## Description
This script exports the selected text to under the cursor in [sioyek](https://sioyek.info/) to a markdown file along with the page number and optional comment.
Your obsidian vault path should be specified in the `obsidian_dir` variable in the python file.
The default name of the markdown file is the same as the document.

## Dependencies
- [Python](https://www.python.org/downloads/)
- [Sioyek](https://sioyek.info/)

## Installation
Install dependencies

Clone the repository 
    
    `git clone https://github.com/THAT-RANDOM-DUD3/sioyek-extension.git`

Add the following to your `prefs_user.config`

    `new_command _highlight_to_obsidian python "PATH TO DOWNLOADED PYTHON FILE" %{file_name} %{file_path} %{page_number} %{selected_text} %{command_text}`

Add the following to your `keys_user.conf`, replace H with your preferred keybind
 
    `_highlight_to_obsidian H`

**Finding your config file:**
- Open sioyek and press `:`, then type `prefs_user` and hit enter — this opens the file directly.
- Or locate it manually:
  - Linux: `~/.config/sioyek/prefs_user.config`
  - Windows: same folder as `sioyek.exe`, or `%LOCALAPPDATA%\sioyek\`
  - Flatpak: `~/.var/app/com.github.ahrm.sioyek/config/sioyek/`

## Usage
- Open sioyek 
- Select some text 
- Press keybind (default `H`)
- Enter optional comment
