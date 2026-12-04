"""مولّد تلقائياً — مكتبة julius لـ APL.

مكتبة julius للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية julius، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JULIUS_FUNCS = {
    "جوليوس_باندس_قسّم_باندس": "julius.bands.SplitBands",
    "جوليوس_باندس_قسّم_باندس_2": "julius.bands.split_bands",
    "جوليوس_باندس_قسّم_باندس_فوروارد": "julius.bands.SplitBands.forward",
    "جوليوس_ريسامبل_ريسامبل_فراك": "julius.resample.ResampleFrac",
    "جوليوس_ريسامبل_ريسامبل_فراك_2": "julius.resample.resample_frac",
    "جوليوس_ريسامبل_ريسامبل_فراك_فوروارد": "julius.resample.ResampleFrac.forward",
    "جوليوس_فتكونف_FFT_كونف_1_د": "julius.fftconv.FFTConv1d",
    "جوليوس_فتكونف_FFT_كونف_1_د_فوروارد": "julius.fftconv.FFTConv1d.forward",
    "جوليوس_فتكونف_فت_كونف_1_د": "julius.fftconv.fft_conv1d",
    "جوليوس_فيلتيرس_باند_باس_صفّي": "julius.filters.BandPassFilter",
    "جوليوس_فيلتيرس_باند_باس_صفّي_فوروارد": "julius.filters.BandPassFilter.forward",
    "جوليوس_فيلتيرس_باندباس_صفّي": "julius.filters.bandpass_filter",
    "جوليوس_فيلتيرس_هيغ_باس_صفّي": "julius.filters.HighPassFilter",
    "جوليوس_فيلتيرس_هيغ_باس_صفّي_فوروارد": "julius.filters.HighPassFilter.forward",
    "جوليوس_فيلتيرس_هيغ_باس_فيلتيرس": "julius.filters.HighPassFilters",
    "جوليوس_فيلتيرس_هيغ_باس_فيلتيرس_فوروارد": "julius.filters.HighPassFilters.forward",
    "جوليوس_فيلتيرس_هيغباس_صفّي": "julius.filters.highpass_filter",
    "جوليوس_فيلتيرس_هيغباس_فيلتيرس": "julius.filters.highpass_filters",
    "جوليوس_كور_بور_تون": "julius.core.pure_tone",
    "جوليوس_كور_حشو_إلى": "julius.core.pad_to",
    "جوليوس_كور_سينك": "julius.core.sinc",
    "جوليوس_كور_فولوم": "julius.core.volume",
    "جوليوس_كور_ميل_إلى_هز": "julius.core.mel_to_hz",
    "جوليوس_كور_ميل_فريكوينسيس": "julius.core.mel_frequencies",
    "جوليوس_كور_هز_إلى_ميل": "julius.core.hz_to_mel",
    "جوليوس_كور_ونفولد": "julius.core.unfold",
    "جوليوس_لوباس_لو_باس_صفّي": "julius.lowpass.LowPassFilter",
    "جوليوس_لوباس_لو_باس_صفّي_فوروارد": "julius.lowpass.LowPassFilter.forward",
    "جوليوس_لوباس_لو_باس_فيلتيرس": "julius.lowpass.LowPassFilters",
    "جوليوس_لوباس_لو_باس_فيلتيرس_فوروارد": "julius.lowpass.LowPassFilters.forward",
    "جوليوس_لوباس_لوباس_صفّي": "julius.lowpass.lowpass_filter",
    "جوليوس_لوباس_لوباس_فيلتيرس": "julius.lowpass.lowpass_filters",
    "جوليوس_وتيلس_تشرونو": "julius.utils.Chrono",
    "جوليوس_وتيلس_سيمبل_ريبر": "julius.utils.simple_repr",
    "جوليوس_وتيلس_ماركدون_تابل": "julius.utils.MarkdownTable",
    "جوليوس_وتيلس_ماركدون_تابل_سطر": "julius.utils.MarkdownTable.line",
    "جوليوس_وتيلس_ماركدون_تابل_هيدير": "julius.utils.MarkdownTable.header",
}

JULIUS_CONSTS = {
}

IMPORT_MODULES = ['julius', 'julius.bands', 'julius.core', 'julius.fftconv', 'julius.filters', 'julius.lowpass', 'julius.resample', 'julius.utils']
IMPORT_CHECK = r"(?<![\w.])(?:julius)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JULIUS_HELP = [
    "# julius - مكتبة julius للغة APL",
]

_JULIUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _julius_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JULIUS_CONSTS:
        return JULIUS_CONSTS[word]
    if word in JULIUS_FUNCS:
        return JULIUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JULIUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JULIUS_TOKEN.sub(_julius_replace, text)
