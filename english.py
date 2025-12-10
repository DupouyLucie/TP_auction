# pylint: disable=missing-docstring
from auction import Auction
from utils import Cli
from itertools import count

class EnglishAuction(Auction):

    def auction_loop(self, opening_bid, bidders):
        standing_bid=opening_bid
        round=True
        while round==True :
            round=False
            for bidder in bidders :
                bid = self.cli.prompt(
                f"Standing bid is {standing_bid}. {bidder} bids:"
            )
                if not bid:
                    continue
                else :
                     round=True
                     bid = int(bid)
                     if bid > standing_bid:
                           standing_bid = bid
                           winner = bidder
        return (standing_bid,standing_bid)


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play('English')