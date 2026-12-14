import time

def print_logo(SHOW_LOGO_DELAY_TIME):
    lines = [
        "       *",
        "     ***",
        "   *****",
        " *******",
    ]

    for line in lines:
        print(line)
        time.sleep(SHOW_LOGO_DELAY_TIME)