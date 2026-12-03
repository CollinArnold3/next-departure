"""Every sound on the site, made from math here, so the repository needs no
audio files and no music license. Each function returns a float array in
[-1, 1] at RATE samples per second."""

import io
import wave

import numpy as np

RATE = 44100
_rng = np.random.default_rng(7)


def _t(seconds: float) -> np.ndarray:
    return np.linspace(0, seconds, int(RATE * seconds), endpoint=False)


def _tone(freq: float, seconds: float, decay: float, harmonics=(1.0, 0.35, 0.12)) -> np.ndarray:
    t = _t(seconds)
    wave_ = sum(a * np.sin(2 * np.pi * freq * (i + 1) * t) for i, a in enumerate(harmonics))
    return wave_ * np.exp(-decay * t)


def _lowpass(x: np.ndarray, cutoff: np.ndarray) -> np.ndarray:
    """One-pole low-pass filter whose cutoff (Hz) can change sample by sample."""
    a = np.exp(-2 * np.pi * np.asarray(cutoff, dtype=float) / RATE) * np.ones_like(x)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def _norm(x: np.ndarray, peak: float = 0.8) -> np.ndarray:
    return x / (np.abs(x).max() + 1e-9) * peak


def cabin_chime() -> np.ndarray:
    """One soft cabin 'bong': plays when an answer is saved."""
    return _norm(_tone(698.5, 0.9, 4.5), 0.45)


def jet_whoosh() -> np.ndarray:
    """A plane passing: filtered noise that swells and fades, 1.4 s."""
    t = _t(1.4)
    noise = _rng.standard_normal(len(t))
    cutoff = 300 + 2200 * np.sin(np.pi * t / 1.4) ** 2
    env = np.sin(np.pi * t / 1.4) ** 1.5
    return _norm(_lowpass(noise, cutoff) * env, 0.6)


def takeoff() -> np.ndarray:
    """Engine spool-up for the first question: rising rumble, 2.2 s."""
    t = _t(2.2)
    noise = _rng.standard_normal(len(t))
    cutoff = 120 + 1600 * (t / 2.2) ** 2
    env = np.minimum(1, t / 1.6) * np.minimum(1, (2.2 - t) / 0.4)
    hum = 0.25 * np.sin(2 * np.pi * (90 + 160 * (t / 2.2) ** 2) * t)
    return _norm(_lowpass(noise, cutoff) * env + hum * env, 0.6)


def arrival_chime() -> np.ndarray:
    """Three-note airport announcement chime for landing."""
    notes = [_tone(f, 0.55, 3.2) for f in (784.0, 622.3, 523.3)]
    return _norm(np.concatenate(notes), 0.55)


def touchdown() -> np.ndarray:
    """Wheels meeting the runway, then the arrival chime."""
    t = _t(0.9)
    thump = _lowpass(_rng.standard_normal(len(t)), np.full(len(t), 180.0)) * np.exp(-5 * t)
    squeak = 0.3 * np.sin(2 * np.pi * 1400 * t) * np.exp(-30 * t)
    return np.concatenate([_norm(thump + squeak, 0.7), np.zeros(int(RATE * 0.15)), arrival_chime()])


def flap_clatter(seconds: float = 1.8) -> np.ndarray:
    """Split-flap board: hundreds of tiny clicks that thin out as letters settle."""
    out = np.zeros(int(RATE * seconds))
    click = _rng.standard_normal(int(RATE * 0.004)) * np.exp(-np.linspace(0, 6, int(RATE * 0.004)))
    n = 420
    times = np.sort(_rng.beta(1.2, 2.6, n) * (seconds - 0.01))
    for s, g in zip((times * RATE).astype(int), _rng.uniform(0.3, 1.0, n)):
        out[s:s + len(click)] += click * g
    return _norm(_lowpass(out, np.full(len(out), 5000.0)), 0.5)


def cabin_ambience(seconds: float = 8.0) -> np.ndarray:
    """Optional low cabin hum (brown noise) that loops smoothly."""
    noise = np.cumsum(_rng.standard_normal(int(RATE * seconds)))
    noise -= _lowpass(noise, np.full(len(noise), 2.0))      # remove drift
    hum = _lowpass(noise, np.full(len(noise), 400.0))
    fade = int(RATE * 0.5)
    hum[:fade] *= np.linspace(0, 1, fade)
    hum[-fade:] *= np.linspace(1, 0, fade)
    return _norm(hum, 0.25)


def to_wav(x: np.ndarray) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    return buf.getvalue()


SOUNDS = {
    "cabin_chime": cabin_chime,
    "jet_whoosh": jet_whoosh,
    "takeoff": takeoff,
    "touchdown": touchdown,
    "flap_clatter": flap_clatter,
    "cabin_ambience": cabin_ambience,
}
