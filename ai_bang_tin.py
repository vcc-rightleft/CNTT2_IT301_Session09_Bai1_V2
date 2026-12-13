from bang_tin import NoticeBoard


def remove_all(board, notice_id):
    removed = 0
    while board.head is not None and board.head.value == notice_id:
        board.head = board.head.next
        board.size -= 1
        removed += 1
    if board.head is None:
        board.tail = None
        return removed
    prev = board.head
    while prev.next is not None:
        if prev.next.value == notice_id:
            if prev.next is board.tail:
                board.tail = prev
            prev.next = prev.next.next
            board.size -= 1
            removed += 1
        else:
            prev = prev.next
    return removed


def count_with_prefix(board, prefix):
    total = 0
    current = board.head
    while current is not None:
        if current.value.startswith(prefix):
            total += 1
        current = current.next
    return total


def oldest(board):
    return board.tail.value if board.tail is not None else None


if __name__ == "__main__":
    print(NoticeBoard().to_text())
