# pylint: disable=missing-docstring
from itertools import count
from auction import Auction
# CLI = Command Line Interface
from utils import Cli


class BlindAuction(Auction):

    def play(self):
        # Input opening bid

        opening_bid=self.oppening("Blind")
        bidders=self.bidders_list()

        # Collect bids
        standing_bid = opening_bid
        winner = None
        for bidder in bidders:
            bid = self.cli.prompt(
                f"Opening bid is {opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            if bid > standing_bid:
                standing_bid = bid
                winner = bidder

        self.Display_winner(winner,standing_bid)

if __name__ == "__main__":
    auction = BlindAuction()
    auction.play()
