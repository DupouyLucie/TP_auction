# pylint: disable=missing-docstring
from itertools import count
# CLI = Command Line Interface
from utils import Cli

class Auction():
    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()
        
    def bidders_list(self):
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")
        return bidders
        
    def Display_winner(self,winner,standing_bid):
            self.cli.display("\n~~~~~~~~\n")
            self.cli.display(f"Winner is {winner}. Winning bid is {standing_bid}.")

if __name__ == "__main__":
    auction = Auction()
    auction.play()