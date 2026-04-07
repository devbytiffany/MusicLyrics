import time
import sys
import os

def print_lyrics():
    lyrics = [
        ("Spent twenty-four hours, I need more hours with you", 0.0),
        ("You spent the weekend getting even, ooh", 3.5),
        ("We spent the late nights making things right between us", 7.0),
        ("", 11.0),
        ("But now it's all good, babe", 13.5),
        ("Roll that Backwood, babe", 15.5),
        ("And play me close", 17.5),
        ("", 19.0),
        ("'Cause girls like you run 'round with guys like me", 20.5),
        ("'Til sundown when I come through", 24.5),
        ("I need a girl like you, yeah-yeah", 27.0),
        ("Girls like you love fun, and yeah, me too", 31.0),
        ("What I want when I come through", 34.5),
        ("I need a girl like you, yeah-yeah", 37.0),
        ("", 41.0),
        ("Yeah-yeah-yeah, yeah-yeah-yeah", 42.0),
        ("I need a girl like you, yeah-yeah", 45.5),
        ("Yeah-yeah-yeah, yeah-yeah-yeah", 49.0),
        ("I need a girl like you", 52.5),
        ("", 56.0),
        ("I spent last night on the last flight to you (Ayy, yeah)", 57.5),
        ("We took a whole day up tryna get way up, ooh", 61.0),
        ("We spent the daylight tryna make things right between us (Oh-oh)", 64.5),
        ("", 68.5),
        ("But now it's all good, babe", 70.5),
        ("Roll that Backwood, babe", 72.5),
        ("And play me close", 74.5),
        ("Yeah", 76.0),
        ("", 77.0),
        ("'Cause girls like you run 'round with guys like me", 78.5),
        ("'Til sundown when I come through", 82.5),
        ("I need a girl like you, yeah-yeah", 85.0),
        ("Girls like you love fun, and yeah, me too", 89.0),
        ("What I want when I come through", 92.5),
        ("I need a girl like you, yeah-yeah", 95.0),
        ("", 99.0),
        ("Yeah-yeah-yeah, yeah-yeah-yeah", 100.0),
        ("I need a girl like you, yeah-yeah", 103.5),
        ("Yeah-yeah-yeah, yeah-yeah-yeah", 107.0),
        ("I need a girl like you, yeah-yeah", 110.5),
        ("(Girls like you)", 114.0),
        ("I need a girl like you, yeah-yeah", 115.5),
        ("(Girls like you)", 119.0),
        ("I need a girl like you", 120.5),
        ("", 124.0),
        ("Maybe it's six forty-five", 137.0),
        ("Maybe I'm barely alive", 140.0),
        ("Maybe you've taken my shit for the last time, yeah", 143.0),
        ("Maybe I know that I'm drunk", 147.0),
        ("Maybe I know you're the one", 150.0),
        ("Maybe I'm thinking it's better if you drive", 153.0),
        ("", 157.0),
        ("Oh, 'cause girls like you run 'round with guys like me", 158.5),
        ("'Til sundown when I come through", 162.5),
        ("I need a girl like you, yeah", 165.0),
        ("'Cause girls like you run 'round with guys like me (Girls like you)", 168.5),
        ("'Til sundown when I come through", 172.5),
        ("I need a girl like you, yeah-yeah (Oh)", 175.0),
        ("Girls like you love fun, and yeah, me too (Girls like you)", 179.0),
        ("What I want when I come through", 182.5),
        ("I need a girl like you, yeah-yeah", 185.0),
        ("", 189.0),
        ("Yeah-yeah-yeah, yeah-yeah-yeah", 190.0),
        ("I need a girl like you, yeah-yeah (Girl like you, hey)", 193.5),
        ("Yeah-yeah-yeah, yeah-yeah-yeah", 197.0),
        ("I need a girl like you", 200.5),
    ]

    print("Starting in 3 seconds... Start your music player manually!")
    time.sleep(3)
    
    start_time = time.time()

    for line, timestamp in lyrics:
        while time.time() - start_time < timestamp:
            time.sleep(0.01)
        if line:
            print(line)
            sys.stdout.flush()

if __name__ == "__main__":
    print_lyrics()