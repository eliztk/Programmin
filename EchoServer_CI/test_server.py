import pytest
from unittest.mock import MagicMock, patch

import server


def test_create_server_success():
    mock_server = MagicMock()

    with patch("server.socket.socket", return_value=mock_server) as mock_socket:
        result = server.create_server()

    assert result is mock_server

    mock_socket.assert_called_once_with(
        server.socket.AF_INET,
        server.socket.SOCK_STREAM
    )

    mock_server.setsockopt.assert_called_once_with(
        server.socket.SOL_SOCKET,
        server.socket.SO_REUSEADDR,
        1
    )

    mock_server.bind.assert_called_once_with((server.HOST, server.PORT))
    mock_server.listen.assert_called_once_with(5)


def test_create_server_error():
    with patch("server.socket.socket", side_effect=OSError):
        with pytest.raises(OSError):
            server.create_server()


def test_handle_client_success():
    mock_conn = MagicMock()

    mock_conn.recv.side_effect = [
        "Привіт".encode("utf-8"),
        b""
    ]

    server.handle_client(mock_conn, ("127.0.0.1", 5000), 1)

    mock_conn.sendall.assert_called_once_with("Привіт".encode("utf-8"))
    mock_conn.recv.assert_called_with(1024)


def test_handle_client_empty_message():
    mock_conn = MagicMock()
    mock_conn.recv.return_value = b""

    server.handle_client(mock_conn, ("127.0.0.1", 5000), 2)

    mock_conn.sendall.assert_not_called()
    mock_conn.recv.assert_called_once_with(1024)


def test_start_server_success():
    mock_server = MagicMock()
    mock_server.__enter__.return_value = mock_server

    mock_conn = MagicMock()

    mock_server.accept.side_effect = [
        (mock_conn, ("127.0.0.1", 5000)),
        KeyboardInterrupt
    ]

    with patch("server.create_server", return_value=mock_server):
        with patch("server.handle_client") as mock_handle:
            with pytest.raises(KeyboardInterrupt):
                server.start_server()

    mock_handle.assert_called_once_with(
        mock_conn,
        ("127.0.0.1", 5000),
        1
    )


def test_start_server_multiple_clients():
    mock_server = MagicMock()
    mock_server.__enter__.return_value = mock_server

    mock_conn1 = MagicMock()
    mock_conn2 = MagicMock()

    mock_server.accept.side_effect = [
        (mock_conn1, ("127.0.0.1", 5001)),
        (mock_conn2, ("127.0.0.1", 5002)),
        KeyboardInterrupt
    ]

    with patch("server.create_server", return_value=mock_server):
        with patch("server.handle_client") as mock_handle:
            with pytest.raises(KeyboardInterrupt):
                server.start_server()

    assert mock_handle.call_count == 2

    assert mock_handle.call_args_list[0].args == (
        mock_conn1,
        ("127.0.0.1", 5001),
        1
    )

    assert mock_handle.call_args_list[1].args == (
        mock_conn2,
        ("127.0.0.1", 5002),
        2
    )


def test_main_success():
    with patch("server.start_server") as mock_start:
        server.main()

    mock_start.assert_called_once()


def test_main_error():
    with patch("server.start_server", side_effect=OSError):
        with pytest.raises(OSError):
            server.main()

def test_intentional_failure():
    assert 1 == 2
