from dominate.tags import *


systems = [
    ("Source", "source", "{spk}_{sid}.wav"),
    ("FramAN", "frame2frame", "{spk}_{sid}.wav"),
    ("TokAN-1", "tokan", "{spk}_{sid}.wav"),
    ("TokAN-2", "tokan_control", "{spk}_{sid}.wav"),
    ("CosyAccent-1", "cosyaccent_pred", "{spk}_{sid}.wav"),
    ("CosyAccent-2", "cosyaccent_control", "{spk}_{sid}.wav"),
]


samples = [
    ("BWC", "Chinese", "arctic_a0026", "It occurred to me that there would have to be an accounting"),
    ("LXC", "Chinese", "arctic_a0059", "His immaculate appearance was gone"),
    ("NCC", "Chinese", "arctic_a0059", "His immaculate appearance was gone"),
    ("TXHC", "Chinese", "arctic_b0439", "The land exchanged its austere robes for the garb of a smiling wanton"),
    ("ABA", "Arabic", "arctic_b0107", "He was sure now of but few things"),
    ("YBAA", "Arabic", "arctic_b0087", "They will search for us between their camp and Churchill"),
    ("ZHAA", "Arabic", "arctic_a0367", "There is not an iota of truth in it certainly not"),
    ("YDCK", "Korean", "arctic_a0233", "I never allow what can't be changed to annoy me"),
    ("YKWK", "Korean", "arctic_b0107", "He was sure now of but few things"),
    ("EBVS", "Spanish", "arctic_b0038", "In her haste to get away she had forgotten these things"),
    ("MBMPS", "Spanish", "arctic_b0434", "The steward has just tendered me a respectful bit of advice"),
    ("NJS", "Spanish", "arctic_b0107", "He was sure now of but few things"),
    ("PNV", "Vietnamese", "arctic_b0107", "He was sure now of but few things"),
]



def get_table(
    root: str = "./samples",
    control_width_px=240,
) -> html_tag:
    _div = div(cls="table-responsive", style="overflow-x: scroll").add(
        table(cls="table table-sm")
    )
    with _div:
        with thead():
            with tr():
                th("Speaker", scope="col")
                for spk, act, _, _ in samples:
                    th(f"{spk} ({act})", scope="col")
        with tbody():
            with tr():
                th(
                    "Text",
                    scope="row",
                    style="position: sticky; left: 0; z-index:10; opacity: 1.0; background-color: white;",
                )
                for _, _, _, text in samples:
                    td(p(text))

            for sys_name, sys_id, fname_pattern in systems:
                with tr():
                    th(
                        sys_name,
                        scope="row",
                        style="white-space: nowrap; position: sticky; left: 0; z-index:10; opacity: 1.0; background-color: white;",
                    )
                    for spk, _, key, _ in samples:
                        fname = fname_pattern.format(spk=spk, sid=key)
                        td(
                            audio(
                                source(
                                    src=f"{root}/{sys_id}/{fname}",
                                    type="audio/wav",
                                ),
                                controls="",
                                style=f"width: {control_width_px:d}px",
                                preload="none",
                            )
                        )
    return _div
