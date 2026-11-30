import nltk
nltk.download('punkt_tab')
import sys

TERMINALS = """
Adj -> "country" | "dreadful" | "enigmatical" | "little" | "moist" | "red"
Adv -> "down" | "here" | "never"
Conj -> "and" | "until"
Det -> "a" | "an" | "his" | "my" | "the"
N -> "armchair" | "companion" | "day" | "door" | "hand" | "he" | "himself"
N -> "holmes" | "home" | "i" | "mess" | "paint" | "palm" | "pipe" | "she"
N -> "smile" | "thursday" | "walk" | "we" | "word"
P -> "at" | "before" | "in" | "of" | "on" | "to"
V -> "arrived" | "came" | "chuckled" | "had" | "lit" | "said" | "sat"
V -> "smiled" | "tell" | "were"
"""

NONTERMINALS = """
S -> Sent Conj Sent | Sent
Sent -> NP VP NP | NP VP | NP VP Adv | VP NP
NP -> N | Det NP | NP P NP | Adj NP | NP Adv
VP -> V | VP P
"""

grammar = nltk.CFG.fromstring(NONTERMINALS + TERMINALS)
parser = nltk.ChartParser(grammar)


def main():

    # If filename specified, read sentence from file
    if len(sys.argv) == 2:
        with open(sys.argv[1]) as f:
            s = f.read()

    # Otherwise, get sentence as input
    else:
        s = input("Sentence: ")

    # Convert input into list of words
    s = preprocess(s)
    print(s)

    # Attempt to parse sentence
    try:
        trees = list(parser.parse(s))
    except ValueError as e:
        print(e)
        return
    if not trees:
        print("Could not parse sentence.")
        return

    # Print each tree with noun phrase chunks
    for tree in trees:
        tree.pretty_print()

        print("Noun Phrase Chunks")
        for np in np_chunk(tree):
            print(" ".join(np.flatten()))


def preprocess(sentence):
    """
    Convert `sentence` to a list of its words.
    Pre-process sentence by converting all characters to lowercase
    and removing any word that does not contain at least one alphabetic
    character.
    """
    words = []
    tokens = nltk.word_tokenize(sentence)
    for token in tokens:
        token = token.lower()
        for char in token:
            if char.isalpha():
                words.append(token)
                break
    return words


def np_chunk(tree):
    """
    Return a list of all noun phrase chunks in the sentence tree.
    A noun phrase chunk is defined as any subtree of the sentence
    whose label is "NP" that does not itself contain any other
    noun phrases as subtrees.
    """
    # print('curr', tree)
    # print(tree.label())
    chunks = []
    if tree.label() == "NP":
        NP_child_flag = False
        for subtree in (tree.subtrees(lambda s: s != tree)):
            if subtree.label() == "NP":
                chunks.extend(np_chunk(subtree))
                NP_child_flag = True
        if not NP_child_flag:
            return [tree]
    else:
        for subtree in tree.subtrees(lambda s: s != tree):
            if subtree.label() == "NP":
                chunks.extend(np_chunk(subtree))
    chunks_no_rep = []
    for chunk in chunks:
        if chunk not in chunks_no_rep:
            chunks_no_rep.append(chunk)
    return chunks_no_rep


if __name__ == "__main__":
    main()
