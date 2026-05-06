let current_frequency = 0
let last_frequency = 0
basic.forever(function on_forever() {
    
    radio.raiseEvent(EventBusSource.MICROBIT_ID_BUTTON_B, EventBusValue.MICROBIT_EVT_ANY)
    current_frequency = Math.map(input.acceleration(Dimension.X), -1024, 1023, 1, 5000)
    music.play(music.createSoundExpression(WaveShape.Sine, Math.map(input.acceleration(Dimension.X), -1024, 1023, 1, 5000), Math.map(input.acceleration(Dimension.Y), -1024, 1023, 1, 5000), randint(0, 1024), randint(0, 1024), randint(40, 100), SoundExpressionEffect.None, InterpolationCurve.Curve), music.PlaybackMode.UntilDone)
    last_frequency = current_frequency
})
