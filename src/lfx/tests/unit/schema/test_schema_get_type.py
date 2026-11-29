from lfx.schema.message import Message
from lfx.schema.schema import LogType, get_type


def _chunks():
    yield "hello"
    yield " world"


def test_get_type_streaming_message_is_stream():
    message = Message(text=_chunks())

    assert get_type(message) == LogType.STREAM


def test_get_type_plain_message_is_message():
    message = Message(text="hello")

    assert get_type(message) == LogType.MESSAGE
