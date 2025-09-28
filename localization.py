import csv

class Localization:
    # Initialize variables
    def __init__(self, localization_file_path):
        self.localization_file_path = localization_file_path
        self.text_dictionary = {}

    # Loads language from file
    def set_language(self, language_name):
        with open(self.localization_file_path) as file:
            csv_reader = csv.reader(file)

            language_options = csv_reader.__next__()

            # Find the index of the first language
            try:
                language_index = language_options.index(language_name)
            # If it's not found, let the user know what they might mess up on and end the function here
            except ValueError:
                print("\033[91mCouldn't find selected language.\nDid you make a typo in the first row of the csv file?\033[0m")
                return

            # Add keys and text
            for lines in csv_reader:
                self.text_dictionary[lines[0]] = lines[language_index]
            file.close()


    # Get the text from loaded language
    def get_text(self, key):
        # Return with found key
        try:
            return self.text_dictionary[key]
        # If key is not found, return with "null"
        except KeyError:
            print(
                "\033[91mCouldn't find text associated with key.\033[0m")
            return "null"