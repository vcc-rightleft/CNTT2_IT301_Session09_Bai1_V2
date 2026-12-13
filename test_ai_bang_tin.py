from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


def assert_board_state(board, expected):
    assert board.to_text() == ' -> '.join(expected + ['None'])
    assert board.size == len(expected)
    if expected:
        assert board.head is not None
        current = board.head
        while current.next is not None:
            current = current.next
        assert board.tail is current
        assert board.tail.value == expected[-1]
        assert board.tail.next is None
    else:
        assert board.head is None
        assert board.tail is None


def test_em_remove_empty():
    board = chain([])
    assert remove_all(board, 'TB101') == 0
    assert_board_state(board, [])


def test_em_remove_head():
    board = chain(['TB101', 'TB101', 'KT1'])
    assert remove_all(board, 'TB101') == 2
    assert_board_state(board, ['KT1'])


def test_em_remove_tail():
    board = chain(['KT1', 'TB101'])
    assert remove_all(board, 'TB101') == 1
    assert_board_state(board, ['KT1'])


def test_em_remove_adjacent():
    board = chain(['KT1', 'TB101', 'TB101', 'KT2'])
    assert remove_all(board, 'TB101') == 2
    assert_board_state(board, ['KT1', 'KT2'])


def test_em_remove_all_match():
    board = chain(['TB101', 'TB101'])
    assert remove_all(board, 'TB101') == 2
    assert_board_state(board, [])


def test_em_remove_single():
    board = chain(['TB101'])
    assert remove_all(board, 'TB101') == 1
    assert_board_state(board, [])


def test_em_remove_missing():
    board = chain(['KT1', 'KT2'])
    assert remove_all(board, 'TB101') == 0
    assert_board_state(board, ['KT1', 'KT2'])


def test_em_remove_adjacent_tail():
    board = chain(['KT1', 'TB101', 'TB101'])
    assert remove_all(board, 'TB101') == 2
    assert_board_state(board, ['KT1'])


def test_em_count_prefix_edges():
    for ids, expected in [([], 0), (['KT1'], 1), (['TB101'], 0),
                          (['KT1', 'KT2', 'TB101', 'KT3'], 3),
                          (['KT1', 'KT2'], 2), (['TB101', 'KT1'], 1)]:
        board = chain(ids)
        assert count_with_prefix(board, 'KT') == expected
        assert_board_state(board, ids)


def test_em_oldest_empty():
    board = chain([])
    assert oldest(board) is None
    assert_board_state(board, [])


def test_em_oldest_single():
    board = chain(['KT1'])
    assert oldest(board) == 'KT1'
    assert_board_state(board, ['KT1'])


def test_em_oldest_after_remove():
    board = chain(['KT1', 'TB101'])
    assert remove_all(board, 'TB101') == 1
    assert oldest(board) == 'KT1'
    assert_board_state(board, ['KT1'])
