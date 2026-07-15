from datetime import datetime as dt
from random import randint

from access_control import access_control
from constants import ADMIN_USERNAME, UNKNOWN_COMMAND


class User:
    """Класс, отвечающий за логику пользователя."""

    def __init__(self):
        self.username = self._get_username()

    def _get_username(self) -> str:
        """Запрашивает имя пользователя и выводит приветствие."""
        try:
            username = input(
                'Представьтесь, пожалуйста, как Вас зовут?\n'
            ).strip()
        except KeyboardInterrupt:
            print('\nВыход из игры. До свидания!')
            exit(0)

        if username == ADMIN_USERNAME:
            print(
                '\nДобро пожаловать, создатель! '
                'Во время игры вам доступны команды "stat", "answer"'
            )
        else:
            print(f'\n{username}, добро пожаловать в игру!')
        return username


class Game:
    """Класс, управляющий игровым процессом."""

    def __init__(self, user: User):
        self.user = user
        self.total_games = 0
        self.start_time = dt.now()

    def run(self) -> None:
        """Запускает игровую сессию (цикл игр)."""
        print(
            '\nВас приветствует игра "Угадай число"!\n'
            'Для выхода нажмите Ctrl+C'
        )
        try:
            while True:
                self.total_games += 1
                self._play_game()
                play_again = input(
                    '\nХотите сыграть ещё? (yes/no) '
                ).strip().lower()
                if play_again not in ('y', 'yes'):
                    break
        except KeyboardInterrupt:
            print('\nИгра завершена. До свидания!')

    def _play_game(self) -> None:
        """Одна игра: генерация числа, ввод пользователя, обработка команд."""
        number = randint(1, 100)
        print(
            '\nУгадайте число от 1 до 100.\n'
            'Для выхода из текущей игры введите команду "stop"'
        )
        while True:
            user_input = input('Введите число или команду: ').strip().lower()

            match user_input:
                case 'stop':
                    return  # выходим из игры, но не из сессии
                case 'stat':
                    self.get_statistics(username=self.user.username)
                case 'answer':
                    self.get_right_answer(number, username=self.user.username)
                case _:
                    try:
                        guess = int(user_input)
                    except ValueError:
                        print(UNKNOWN_COMMAND)
                        continue

                    if self._check_number(guess, number):
                        return  # угадали — выходим из игры

    @access_control
    def get_statistics(self, *args, **kwargs) -> None:
        """Выводит статистику (декорирован доступом)."""
        game_time = dt.now() - self.start_time
        print(
            f'Общее время игры: {game_time}, '
            f'текущая игра - №{self.total_games}'
        )

    @access_control
    def get_right_answer(self, number: int, *args, **kwargs) -> None:
        """Показывает правильный ответ (декорирован доступом)."""
        print(f'Правильный ответ: {number}')

    def _check_number(self, guess: int, number: int) -> bool:
        """Проверяет догадку и выводит подсказку.
        Возвращает True при угадывании.
        """
        if guess == number:
            print(
                f'Отличная интуиция, {self.user.username}! Вы угадали число :)'
            )
            return True
        if guess < number:
            print('Ваше число меньше того, что загадано.')
        else:
            print('Ваше число больше того, что загадано.')
        return False


if __name__ == '__main__':
    user = User()
    game = Game(user)
    game.run()
