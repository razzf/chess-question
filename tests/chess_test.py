import pytest

from chess import validation_choose_white, validation_choose_black, take_pieces


def test_correct_white_input():
    assert validation_choose_white("king a1") == ("king", "a1")
    assert validation_choose_white("pawn a2") == ("pawn", "a2")


def test_correct_black_input():
    assert validation_choose_black("a8", 16, [], ("pawn", 1, 1)) == (["a8"], [0, 0])
    assert validation_choose_black("h1", 16, [], ("king", 1, 1)) == (["h1"], [7, 7])


# Test boards for test_take_pieces()

board_1 = [[" ", " ", " ", " ", " ", " ", " ", " "],    # row 0
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", "x", " ", " ", " ", " ", " ", " "],
           [" ", " ", "k", " ", " ", " ", " ", " "],
           [" ", " ", " ", "x", " ", " ", " ", " "]]    # row 7

board_2 = [[" ", " ", " ", " ", " ", " ", " ", " "],    # row 0
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", "x", "x", " ", " "],
           [" ", " ", " ", "x", "p", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "],
           [" ", " ", " ", " ", " ", " ", " ", " "]]    # row 7

def test_take_pieces():
    assert take_pieces("king", 6, 2, board_1) == [[7, 3], [5, 1]]
    assert take_pieces("pawn", 5, 4, board_2) == [[4, 5]]
 

def test_wrong_white_input():
    with pytest.raises(ValueError):
        validation_choose_white("queen a5")
    with pytest.raises(ValueError):
        validation_choose_white("pawn aa5")


def test_wrong_black_input():
    with pytest.raises(ValueError):
        validation_choose_black("queen a5", 16, [], ("pawn", 1, 1))
    with pytest.raises(ValueError):
        # test occupied square with white piece
        validation_choose_black("a8", 16, [], ("pawn", 0, 0))
    with pytest.raises(ValueError):
        # test occupied square with black piece
        validation_choose_black("a8", 15, [[0,0]], ("pawn", 1, 1))        
    with pytest.raises(ValueError):
        # test 'done' too early
        validation_choose_black("done", 16, [], ("pawn", 1, 1))   