"""A dog's one-line Yelp review of living with its owner."""

import hashlib
import os

REVIEW = (
    "★★★★☆ He asks 'who's a good boy?' like nine years of evidence "
    "settled nothing, then warms my towel in winter. Insulting. "
    "Luxurious. I renew my lease annually."
)
EXPECTED_BYTES = 168
EXPECTED_SHA256 = "b2c64dbdd16067b15cc98aa7c72237feb7aaec8c31318ddb728f238e2ff7ff98"


def main() -> None:
    data = REVIEW.encode("utf-8")
    assert len(REVIEW) <= 199, "review exceeds the 199-character cap"
    assert len(data) == EXPECTED_BYTES, "review byte count changed"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "review changed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
