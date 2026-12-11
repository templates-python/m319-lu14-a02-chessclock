"""Simulates a chess clock."""

from datetime import datetime, timedelta


def chessclock():
    """
    Simple chess clock: after the start, every press of ENTER prints the elapsed time.
    :return: None
    """
    print('[Für Start Enter drücken]')
    input()
    time_start = datetime.now()

    while True:
        if input() == '':
            elapsed = datetime.now() - time_start
            print(f'Spielzeit {timedelta(seconds=elapsed.seconds)}')


def chessclock_dual():
    """
    Chess clock for two players: every press of ENTER ends the turn of the current player
    and prints the playing time of both players.
    :return: None
    """
    time_a = timedelta()
    time_b = timedelta()
    actual_player = 'A'

    print('[Für Start Enter drücken]')
    input()
    print('Spieler A ist dran')
    time_start = datetime.now()

    while True:
        if input() == '':
            elapsed = datetime.now() - time_start
            playtime = timedelta(seconds=elapsed.seconds)
            if actual_player == 'A':
                time_a += playtime
                actual_player = 'B'
            else:
                time_b += playtime
                actual_player = 'A'
            time_start = datetime.now()
            print(f'Zeit Spieler A: {time_a}')
            print(f'Zeit Spieler B: {time_b}')
            print(f'Aktueller Spieler: {actual_player}')


if __name__ == '__main__':
    chessclock_dual()
