"""Проверить повтор записи результата после потери подтверждения."""

from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory


def finish(device, attempt, *, interrupt=False):
    with device:
        device.execute("INSERT INTO rounds VALUES (?, ?, ?)", attempt)
        if interrupt:
            raise InterruptedError
        device.execute("INSERT INTO outbox VALUES (?, ?)", attempt[:2])


def pending(device):
    return device.execute("""
        SELECT player, attempt, duration_ms FROM rounds
        JOIN outbox USING (player, attempt)
    """).fetchone()


def receive(server, attempt):
    with server:
        added = server.execute("""
            INSERT INTO receipts VALUES (?, ?, ?)
            ON CONFLICT (player, attempt) DO NOTHING
        """, attempt)
        if not added.rowcount:
            previous, = server.execute("""
                SELECT duration_ms FROM receipts WHERE player=? AND attempt=?
            """, attempt[:2]).fetchone()
            if previous != attempt[2]:
                raise ValueError("Под тем же ключом поступило другое время.")
            return "duplicate"
        server.execute("INSERT INTO ranking VALUES (?, ?, ?)", attempt)
        return "saved"


def count(server):
    return server.execute("SELECT COUNT(*) FROM ranking").fetchone()[0]


def experiment(root):
    device_db = root / "device.db"
    server_db = root / "server.db"
    attempt = ("A", 1, 34800)
    with closing(sqlite3.connect(device_db)) as device, closing(sqlite3.connect(server_db)) as server:
        device.executescript("""
            CREATE TABLE rounds(player TEXT, attempt INTEGER, duration_ms INTEGER, PRIMARY KEY(player, attempt));
            CREATE TABLE outbox(player TEXT, attempt INTEGER, PRIMARY KEY(player, attempt));
        """)
        server.executescript("""
            CREATE TABLE receipts(player TEXT, attempt INTEGER, duration_ms INTEGER, PRIMARY KEY(player, attempt));
            CREATE TABLE ranking(player TEXT, attempt INTEGER, duration_ms INTEGER);
        """)
        try:
            finish(device, attempt, interrupt=True)
        except InterruptedError:
            pass
        results = {"rollback": [device.execute("SELECT COUNT(*) FROM rounds").fetchone()[0],
                                device.execute("SELECT COUNT(*) FROM outbox").fetchone()[0]]}
        finish(device, attempt)
        receive(server, pending(device))
        # После фиксации на сервере теряется ответ. Сообщение остаётся на устройстве.

    with closing(sqlite3.connect(device_db)) as device, closing(sqlite3.connect(server_db)) as server:
        replay = pending(device)
        results["restart"] = [receive(server, replay), count(server)]
        with device:
            device.execute("DELETE FROM outbox WHERE player=? AND attempt=?", replay[:2])
        results["acknowledged"] = pending(device) is None
        try:
            receive(server, ("A", 1, 50000))
        except ValueError as error:
            results["conflict"] = [str(error), server.execute("SELECT duration_ms FROM ranking").fetchall()]
        # На отдельной копии воспроизводим преждевременное удаление ключей.
        with closing(sqlite3.connect(":memory:")) as expired:
            server.backup(expired)
            with expired:
                expired.execute("DELETE FROM receipts")
            receive(expired, replay)
            results["expired"] = count(expired)
        results["other_player"] = [receive(server, ("B", 1, 34800)), count(server)]
        return results


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        for scenario, value in experiment(Path(tmp)).items():
            print(scenario, value)
