import os
import sys

obsidian_dir = "/home/alphe/Documents/Zettlekasten"

try:
    file_name = sys.argv[1].removesuffix(".pdf")  # Remove trailing file extension

    # Document Path is needed if I later implement link feature
    document_path = sys.argv[2]
    page_number = int(sys.argv[3]) + 1  # Page numbers are zero indexed
    selected_text = sys.argv[4]
    optional_comment = sys.argv[5]

    note_name_with_path = obsidian_dir + "/Ref. " + file_name + ".md"

    if os.path.exists(note_name_with_path):
        print("Directory exists updating file with new highlight....")
        print("writing output to file")
        with open(note_name_with_path, "a") as note:
            print(page_number, selected_text, optional_comment, end="\n\n", file=note)
    else:
        print("File Does not exist creating new file....")
        with open(note_name_with_path, "w") as note:
            print(page_number, selected_text, optional_comment, end="\n\n", file=note)

except IndexError:
    print("Five arguments must be passed into the program")
