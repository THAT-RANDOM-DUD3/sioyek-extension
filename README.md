# Sioyek extension for Obsidian

Export selected text from [Sioyek](https://sioyek.info/) directly into an Obsidian markdown note, together with the PDF page number and an optional comment.

Each PDF gets a note named `Ref. <document>.md`. Repeated exports from the same document are appended to the same note.

## Features

- Export the current Sioyek text selection with one keybind.
- Keep the PDF page number with every exported highlight.
- Add an optional comment from Sioyek's command prompt.
- Append multiple highlights from the same PDF to one note.
- Preserve Unicode text using UTF-8.
- Configure the Obsidian vault without editing the script.

## Requirements

- [Python 3](https://www.python.org/downloads/)
- [Sioyek](https://sioyek.info/)
- An Obsidian vault or any directory where you want the markdown notes written

## Installation

Clone this repository or download `script.py` somewhere permanent:

```sh
git clone https://github.com/THAT-RANDOM-DUD3/sioyek-extension.git
```

### 1. Configure your Obsidian vault

Set the `SIOYEK_OBSIDIAN_DIR` environment variable to your vault directory.

Linux/macOS:

```sh
export SIOYEK_OBSIDIAN_DIR="$HOME/Documents/My Vault"
```

To keep it across terminal sessions, add the line to your shell profile such as `~/.bashrc` or `~/.zshrc`.

Windows PowerShell:

```powershell
[Environment]::SetEnvironmentVariable(
    "SIOYEK_OBSIDIAN_DIR",
    "$HOME\Documents\My Vault",
    "User"
)
```

Restart Sioyek after changing the environment variable. If it is not set, the script falls back to `~/Documents/Zettlekasten`.

### 2. Add the Sioyek command

Open `prefs_user.config` and add:

```text
new_command _highlight_to_obsidian python "/absolute/path/to/script.py" "%{file_name}" "%{file_path}" "%{page_number}" "%{selected_text}" "%{command_text}"
```

On systems where Python is installed as `python3`, use `python3` instead of `python`.

The quotes around Sioyek placeholders are intentional: file names, paths, selected text, and comments can contain spaces.

### 3. Add a keybind

Open `keys_user.config` and add:

```text
_highlight_to_obsidian H
```

Replace `H` with your preferred key.

## Finding Sioyek's config files

The easiest method is to open Sioyek, press `:`, type `prefs_user`, and press Enter.

Common locations:

- Linux: `~/.config/sioyek/prefs_user.config`
- Windows: next to `sioyek.exe` or under `%LOCALAPPDATA%\sioyek\`
- Flatpak: `~/.var/app/com.github.ahrm.sioyek/config/sioyek/`

You can open the key configuration in the same way with `keys_user`.

## Usage

1. Open a PDF in Sioyek.
2. Select some text.
3. Press your configured keybind.
4. Enter an optional comment and submit it.
5. The highlight is appended to `Ref. <document>.md` in your configured vault.

A resulting note currently looks like:

```text
12 selected text from the PDF optional comment

18 another highlight another comment
```

## Troubleshooting

**`Obsidian vault not found`**

Check that `SIOYEK_OBSIDIAN_DIR` points to an existing directory and restart Sioyek after changing it.

**The command cannot find Python**

Try `python3` instead of `python`, or put the absolute path to the Python executable in `new_command`.

**Paths or selections with spaces are split into multiple arguments**

Make sure every Sioyek placeholder in `new_command` is quoted exactly as shown in the installation example.

## Development

The script uses only the Python standard library. Run the tests from the repository root with:

```sh
python -m unittest discover -s tests -v
```
