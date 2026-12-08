from datetime import datetime


class Post:
    def __init__(self, post_id, title, subtitle, body, author, date) -> None:
        self.id = post_id
        self.title = title
        self.subtitle = subtitle
        self.body = body
        self.author = author
        self.date = formatted_date(date)


def formatted_date(raw_date):
    date_obj = datetime.strptime(raw_date, "%m/%d/%Y")

    # Output: November 03, 2020
    formatted_date = date_obj.strftime("%B %d, %Y")
    return formatted_date
