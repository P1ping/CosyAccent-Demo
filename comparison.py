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
    ("BWC", "Chinese", "arctic_a0436", "But Martin smiled a superior smile"),
    ("BWC", "Chinese", "arctic_a0521", "Without them he could not run his empire"),
    ("LXC", "Chinese", "arctic_b0038", "In her haste to get away she had forgotten these things"),
    ("LXC", "Chinese", "arctic_a0300", "From my earliest recollection my sleep was a period of terror"),
    ("NCC", "Chinese", "arctic_a0396", "A rising tide of fat had submerged them"),
    ("NCC", "Chinese", "arctic_b0299", "Miss Brodie's smile was slightly sarcastic"),
    ("TXHC", "Chinese", "arctic_b0515", "But already he had composed himself"),
    ("TXHC", "Chinese", "arctic_b0048", "He looked like one who had passed through an uncomfortable hour or two"),
    ("ASI", "Hindi", "arctic_a0045", "He moved away as quietly as he had come"),
    ("ASI", "Hindi", "arctic_a0026", "It occurred to me that there would have to be an accounting"),
    ("RRBI", "Hindi", "arctic_a0391", "But he reconciled himself to it by an act of faith"),
    ("RRBI", "Hindi", "arctic_a0543", "I had been born with no organic chemical predisposition toward alcohol"),
    ("SVBI", "Hindi", "arctic_b0353", "I want to know how all this is possible"),
    ("SVBI", "Hindi", "arctic_b0223", "They likewise are disinclined to being eaten"),
    ("TNI", "Hindi", "arctic_a0154", "He was smooth shaven and his hair and eyes were black"),
    ("TNI", "Hindi", "arctic_a0367", "There is not an iota of truth in it certainly not"),
    ("ABA", "Arabic", "arctic_a0046", "The girl faced him her eyes shining with sudden fear"),
    ("ABA", "Arabic", "arctic_b0344", "Lots of men take women buggy riding"),
    ("SKA", "Arabic", "arctic_a0463", "They are his tongue by which he makes his knowledge articulate"),
    ("SKA", "Arabic", "arctic_a0059", "His immaculate appearance was gone"),
    ("YBAA", "Arabic", "arctic_a0109", "Do you know that you are shaking my confidence in you"),
    ("YBAA", "Arabic", "arctic_b0087", "They will search for us between their camp and Churchill"),
    ("ZHAA", "Arabic", "arctic_b0490", "What an excited whispering and conferring took place"),
    ("ZHAA", "Arabic", "arctic_b0154", "That is the strange part of it"),
    ("HJK", "Korean", "arctic_b0238", "The very thought of the effort to swim over was nauseating"),
    ("HJK", "Korean", "arctic_b0032", "He caught himself with a jerk"),
    ("HKK", "Korean", "arctic_b0004", "When I can't see beauty in woman I want to die"),
    ("HKK", "Korean", "arctic_b0140", "They edged nearer and stood shoulder to shoulder facing their world"),
    ("YDCK", "Korean", "arctic_a0225", "I was brought up the way most girls in Hawaii are brought up"),
    ("YDCK", "Korean", "arctic_a0290", "One by one the boys were captured"),
    ("YKWK", "Korean", "arctic_a0424", "Obviously it was a disease that could be contracted by contact"),
    ("YKWK", "Korean", "arctic_b0419", "Your father's fifth command he nodded"),
    ("EBVS", "Spanish", "arctic_b0107", "He was sure now of but few things"),
    ("EBVS", "Spanish", "arctic_b0025", "Now you understand"),
    ("ERMS", "Spanish", "arctic_b0439", "The land exchanged its austere robes for the garb of a smiling wanton"),
    ("ERMS", "Spanish", "arctic_b0037", "Philip knew that she was not an Indian"),
    ("MBMPS", "Spanish", "arctic_a0551", "All an appearance can know is mirage"),
    ("MBMPS", "Spanish", "arctic_a0354", "Fresh meat they failed to obtain"),
    ("NJS", "Spanish", "arctic_b0029", "All operations have been carried on from Montreal and Toronto"),
    ("NJS", "Spanish", "arctic_a0368", "I just do appreciate it without being able to express my feelings"),
    ("HQTV", "Vietnamese", "arctic_a0268", "Now go ahead and tell me in a straightforward way what has happened"),
    ("HQTV", "Vietnamese", "arctic_b0343", "But how are you going to do it"),
    ("PNV", "Vietnamese", "arctic_a0103", "But there came no promise from the bow of the canoe"),
    ("PNV", "Vietnamese", "arctic_a0175", "Down there the earth was already swelling with life"),
    ("BDL", "American", "arctic_b0128", "Philip bent low over Pierre."),
    ("BDL", "American", "arctic_a0312", "It lived in perpetual apprehension of that quarter of the compass."),
    ("CLB", "American", "arctic_b0383", "A bush chief had died a natural death."),
    ("CLB", "American", "arctic_b0145", "Besides, had he not whipped the big owl in the forest."),
    ("RMS", "American", "arctic_a0216", "The other felt a sudden wave of irritation rush through him."),
    ("RMS", "American", "arctic_a0389", "Mab, she said."),
    ("SLT", "American", "arctic_a0053", "Suddenly his fingers closed tightly over the handkerchief."),
    ("SLT", "American", "arctic_b0095", "He heard a sound which brought him quickly into consciousness of day."),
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
