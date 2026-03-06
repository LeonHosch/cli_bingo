import argparse
import os
from random import shuffle, choice, randint
from pathlib import Path as path

# Choose the relative path to the challenges file
BASE_DIR = path(r"Your\Path\Here")  # Change this to the path of the folder containing the "source" folder and the "Generated Bingos" folder
SOURCE_DIR = BASE_DIR / "source"
OUTPUT_DIR = BASE_DIR / "Generated Bingos"
std_filename = "standard" + ".txt"

# Choose the name of the bingo board, the size of the board, and how many challenges of each difficulty to include at minimum
std_name = "Bingo" + "_" + str(randint(0, 10000))
std_size = 5    # Board size (size x size)
std_easy = 0    # Minimum number of easy challenges - will be selected first
std_medium = 0  # Minimum number of medium challenges - will be selected second
std_hard = 0    # Minimum number of hard challenges - will be selected third


class Bingo:

    def __init__(self, size:int=5, easy:int=0, medium:int=0, hard:int=0, name:str="Bingo_Board_" + str(randint(0, 10000)), filepath:str=OUTPUT_DIR / std_filename):
        self.size = int(size)
        self.easy = int(easy) 
        self.medium = int(medium)
        self.hard = int(hard)
        self.name = name
        self.filepath = filepath
        self.easy_challenges = []
        self.medium_challenges = []
        self.hard_challenges = []
        self.selected_challenges = []
        self.get_challenges()
        self.pick_challenges()
        self.create_board()

    def get_challenges(self):
        with open(self.filepath, "r") as challenges:
            for line in challenges:
                if line.startswith("easy:"):
                    self.easy_challenges.append(line[5:].strip())
                elif line.startswith("medium:"):
                    self.medium_challenges.append(line[7:].strip())
                elif line.startswith("hard:"):
                    self.hard_challenges.append(line[5:].strip())
        return

    def pick_challenges(self):
        self.selected_challenges = []
        for i in range(self.size * self.size):
            if self.easy:
                try:
                    challenge = choice(self.easy_challenges)
                    self.selected_challenges.append(challenge)
                    self.easy_challenges.remove(challenge)
                    self.easy -= 1
                except IndexError:
                    print("Error: Not enough easy challenges to fill the bingo board")
                    exit(1)
            elif self.medium:
                try:
                    challenge = choice(self.medium_challenges)
                    self.selected_challenges.append(challenge)
                    self.medium_challenges.remove(challenge)
                    self.medium -= 1
                except IndexError:
                    print("Error: Not enough medium challenges to fill the bingo board")
                    exit(1)
            elif self.hard:
                try:
                    challenge = choice(self.hard_challenges)
                    self.selected_challenges.append(challenge)
                    self.hard_challenges.remove(challenge)
                    self.hard -= 1
                except IndexError:
                    print("Error: Not enough hard challenges to fill the bingo board")
                    exit(1)
            else:
                try:
                    challenge = choice(self.easy_challenges + self.medium_challenges + self.hard_challenges)
                    self.selected_challenges.append(challenge)
                    if challenge in self.easy_challenges:
                        self.easy_challenges.remove(challenge)
                    elif challenge in self.medium_challenges:
                        self.medium_challenges.remove(challenge)
                    elif challenge in self.hard_challenges:
                        self.hard_challenges.remove(challenge)
                except IndexError:
                    print("Error: Not enough challenges of any difficulty to fill the bingo board")
                    exit(1)
        return

    def create_board(self):
        self.board = []
        shuffle(self.selected_challenges)
        for i in range(self.size):
            self.board.append([])
            for j in range(self.size):
                self.board[i].append(self.selected_challenges[0])
                self.selected_challenges.pop(0)
        self.export_board()

        return
    
    def print_challenges(self):
        for challenge in self.easy_challenges:
            print("Easy: " + challenge)
        for challenge in self.medium_challenges:
            print("Medium: " + challenge)
        for challenge in self.hard_challenges:
            print("Hard: " + challenge)

    def export_board(self):
        output_dir = path(OUTPUT_DIR)
        output_dir.mkdir(exist_ok=True)
        with open(OUTPUT_DIR / (self.name + ".csv"), "w") as board:
            for i, row in enumerate(self.board):
                for j in range(len(row)):
                    board.write(self.board[i][j])
                    if j != len(row) - 1:
                        board.write(",")
                    elif i != self.size - 1:
                        board.write("\n")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "command",
        nargs="?",
        choices=["source", "folder", "clear"],
        help="Type 'bingo source' to open the source folder"
    )

    parser.add_argument(
        "--difficulty", "-d",
        choices=["easy", "medium", "hard"],
        help="Preset for the difficulty of the bingo board"
    )

    parser.add_argument(
        "--size", "-s",
        type=int,
        default=std_size,
        help="Size of the bingo board (size x size)"
    )

    parser.add_argument(
        "--name", "-n",
        type=str,
        default=std_name,
        help="Name of the bingo board (also the name of the exported .csv file)"
    )

    parser.add_argument(
        "--path", "-p",
        type=str,
        default=std_filename,
        help="Name of the .txt file in the source folder"
    )

    args = parser.parse_args()

    if args.command == "source":
        os.startfile(SOURCE_DIR)
        exit()
    elif args.command == "folder":
        os.startfile(OUTPUT_DIR)
        exit()
    elif args.command == "clear":
        for file in os.listdir(OUTPUT_DIR):
            if file.endswith(".csv"):
                os.remove(OUTPUT_DIR / file)
        print("Cleared generated bingo boards")
        exit()

    if args.size < 3:
        print("Size must be at least 3")
        exit()
    elif args.size > 6:
        print("Size must be at most 6")
        exit()
    size = args.size

    # sets the number of easy, medium, and hard challenges to include based on the given difficulty (if given) and size of the board
    if args.difficulty:
        if args.difficulty == "easy":
            easy = int(0.6 * std_size * std_size)
            medium = int(std_size * std_size - (std_easy))
            hard = int(0)
        elif args.difficulty == "medium":
            easy = int(0.2 * args.size * args.size)
            medium = int(0.6 * args.size * args.size) 
            hard = int(std_size * std_size - (std_easy + std_medium))
        elif args.difficulty == "hard":
            easy = int(0)
            medium = int(0.4 * args.size * args.size) 
            hard = int(std_size * std_size - (std_medium))
    else:
        easy = std_easy
        medium = std_medium
        hard = std_hard

    # formats the name of the bingo board based on the given name, size, and difficulty (if given)
    if args.difficulty:
        difficulty = args.difficulty
        name = args.name + "_" + str(std_size) + "x" + str(std_size) + "_" + args.difficulty
    else:
        difficulty = "standard"
        name = args.name + "_" + str(std_size) + "x" + str(std_size) + "_standard"

    # exits if the given filepath does not exist
    filepath = SOURCE_DIR / args.path
    if not filepath.is_file():
        print("Filepath does not exist")
        exit()

    print("Generating " + difficulty + " bingo board...")
    generate_bingo = Bingo(size, easy, medium, hard, name, filepath)
    print(f'Bingo board generated and exported as {name}.csv in "{OUTPUT_DIR}"')
    os.startfile(OUTPUT_DIR)
