# pylint: disable=missing-docstring
from itertools import count
# CLI = Command Line Interface
from utils import Cli

class Auction():
    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()
    
    def oppening(self,type):
        self.cli.display(f"Started auction of type: {type}")
        opening_bid = self.cli.prompt('Please enter the amount for the opening bid:')
        opening_bid = int(opening_bid)
        self.cli.display(f"Opening bid is: {opening_bid}")
        return opening_bid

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
    
    def auction_loop(self, opening_bid, bidders):
        raise NotImplementedError("subclasses must implemented this method")

    def play(self, type):
        opening_bid=self.oppening(type)
        bidders=self.bidders_list()
        standing_bid = opening_bid
        winner = None
        self.auction_loop(opening_bid, bidders)
        self.Display_winner(winner,standing_bid)

if __name__ == "__main__":
    auction = Auction()
    auction.play()