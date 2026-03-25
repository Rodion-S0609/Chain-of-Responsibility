from abc import ABC, abstractmethod

class SupportHandler(ABC):
    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):
        self._next_handler = handler
        return handler

    @abstractmethod
    def handle(self, request: str):
        if self._next_handler:
            return self._next_handler.handle(request)
        return "Проблема не решена: требуется личное присутствие специалиста."

class Operator(SupportHandler):
    def handle(self, request: str):
        if request == "сбросить пароль":
            return f"Оператор: Я помог вам {request}."
        return super().handle(request)

class Engineer(SupportHandler):
    def handle(self, request: str):
        if request == "настроить роутер":
            return f"Инженер: Я помог вам {request}."
        return super().handle(request)

class Architect(SupportHandler):
    def handle(self, request: str):
        if request == "лежит сервер":
            return f"Архитектор: Срочно чиню, {request} — это серьезно."
        return super().handle(request)

if __name__ == "__main__":
    support_line = Operator()
    support_line.set_next(Engineer()).set_next(Architect())

    requests = ["сбросить пароль", "настроить роутер", "лежит сервер", "купить кофе"]

    for req in requests:
        print(f"Запрос: {req}")
        print(f"Ответ: {support_line.handle(req)}\n")
