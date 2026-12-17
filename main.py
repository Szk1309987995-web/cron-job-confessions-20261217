"""Cron Job Confessions: a one-line excuse for a cron job that fired
every minute instead of once a month."""

LINE = "I misread 'monthly' as 'minutely' \u2014 so I ran the job 43,200 times this month. Technically, we're ahead of schedule."


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
