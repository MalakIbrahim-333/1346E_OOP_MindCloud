class VotingSystem:
    def __init__(self):
        # Private dictionary to store candidates and their votes
        self.__candidates = {}

    def add_candidate(self, name):
        "Add a new candidate with 0 initial votes if not already present."
        if name in self.__candidates:
            print(f"Candidate '{name}' already exists.")
        else:
            self.__candidates[name] = 0
            print(f"Candidate '{name}' added.")

    def remove_candidate(self, name):
        "Remove a candidate if present."
        if name in self.__candidates:
            del self.__candidates[name]
            print(f"Candidate '{name}' removed.")
        else:
            print(f"Candidate '{name}' does not exist.")

    def vote_to_candidate(self, name):
        "Cast a vote to an existing candidate."
        if name in self.__candidates:
            self.__candidates[name] += 1
            print(f"Vote cast for '{name}'.")
        else:
            print(f"Candidate '{name}' does not exist.")

    def display_winner(self):
        "Display the winner(s) with the highest votes."
        if not self.__candidates:
            print("No candidates in the voting.")
            return
        max_votes = max(self.__candidates.values())
        if max_votes == 0:
            print("No votes have been cast yet.")
            return
        winners = [name for name, votes in self.__candidates.items() if votes == max_votes]
        print("Winner(s):")
        for winner in winners:
            print(f"{winner} with {max_votes} votes.")

# Uncomment to test:
#vs = VotingSystem()
#vs.add_candidate("Malak")
#vs.add_candidate("Maya")
#vs.vote_to_candidate("Malak")
#vs.vote_to_candidate("Malak")
#vs.vote_to_candidate("Maya")
#vs.vote_to_candidate("Malak")
#vs.display_winner()