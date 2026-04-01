def alert_beep(frequency: int = 1500, duration: int = 700) -> None:
    try:
        import winsound
        winsound.Beep(frequency, duration)
    except (ImportError, RuntimeError):
        print(" ALERT!")