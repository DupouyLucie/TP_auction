# pylint: disable=missing-docstring
from itertools import count
from auction import Auction
# CLI = Command Line Interface
from utils import Cli


class BlindAuction(Auction):

    def auction_loop(self, opening_bid, bidders):
        standing_bid=opening_bid
        for bidder in bidders:
            bid = self.cli.prompt(
                f"Opening bid is {opening_bid}. {bidder} bids:"
            )
            bid = int(bid)
            if bid > standing_bid:
                standing_bid = bid
                winner = bidder
        return (standing_bid,winner)


if __name__ == "__main__":
    auction = BlindAuction()
    auction.play("Blind")
