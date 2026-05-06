current_frequency = 0
last_frequency = 0

def on_forever():
    global current_frequency, last_frequency
    radio.raise_event(EventBusSource.MICROBIT_ID_BUTTON_B,
        EventBusValue.MICROBIT_EVT_ANY)
    current_frequency = Math.map(input.acceleration(Dimension.X), -1024, 1023, 1, 5000)
    music.play(music.create_sound_expression(WaveShape.SINE,
            Math.map(input.acceleration(Dimension.X), -1024, 1023, 1, 5000),
            Math.map(input.acceleration(Dimension.Y), -1024, 1023, 1, 5000),
            randint(0, 1024),
            randint(0, 1024),
            randint(40, 100),
            SoundExpressionEffect.NONE,
            InterpolationCurve.CURVE),
        music.PlaybackMode.UNTIL_DONE)
    last_frequency = current_frequency
basic.forever(on_forever)
