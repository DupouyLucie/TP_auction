# pylint: disable=missing-docstring
from auction import Auction
from utils import Cli
from itertools import count

class EnglishAuction(Auction):

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def play(self):
        opening_bid=self.oppening("English")
        bidders=self.bidders_list()


        # Collect bids
        standing_bid = opening_bid
        winner = None

        nb_init= len(bidders) 
        nb=nb_init # nombre de gens qui ont pariés au dernier tour
        while nb >0:
            nb=nb_init
            for bidder in bidders :
                bid = self.cli.prompt(
                f"Standing bid is {standing_bid}. {bidder} bids:"
            )
                if not bid:
                    nb=nb-1
                else :
                     bid = int(bid)
                     if bid > standing_bid:
                           standing_bid = bid
                           winner = bidder

        self.Display_winner(winner,standing_bid)


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()