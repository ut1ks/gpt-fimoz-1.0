#пацик здесь пиши парсер пацанский я прост как затычку простой нахуярю
#

def parse_mail(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read().lower().split()