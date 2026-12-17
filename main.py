"""Group-chat peace treaty, delivered as a single line.

This tiny program exists for one reason: to print the message
that ends the argument and to save that same message to a file.
No arguments, no options, no drama -- unlike the chat itself,
which has been arguing about Christmas for three days straight.
"""

import os

# The whole entry lives in this one constant: a total surrender
# on hosting, cooking and paying, with the punch saved for the
# last few words. Everything else is just handing it over.
ENTRY = "Fine, I'll host Christmas, cook for 14, and pay for it — just someone else tell Mom her fruitcake is staying in 2019."


def main():
    """Write the entry to /output/entry.txt and print it too.

    The output directory is created first so the script works
    even on a fresh machine where /output does not exist yet.
    """
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
