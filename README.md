# Evolution — The Complete Course

A study book by **Yash Kavaiya**. It follows the YouTube playlist
[*Evolution*](https://www.youtube.com/playlist?list=PLPMjy9AxmUA4R-Qg5gTuGZhXUcS4y9Dh_) by **Arpit Explains**, one video at a time.

**Download the PDF:** [latest release](../../releases/tag/latest). GitHub Actions rebuilds it on every push to `main`.

![cover](cover.png)

## Contents

The book has 14 chapters in six parts, one chapter per video in playlist order:

| Ch. | Title | Video |
|---|---|---|
| 1 | How Evolution Works: Darwin's Theory Explained | [hrwg-Azh4po](https://youtu.be/hrwg-Azh4po) |
| 2 | Why Are There Still Monkeys? | [0KslFimi_f4](https://youtu.be/0KslFimi_f4) |
| 3 | Why Don't We See Species Evolving? | [nImzM_ngEoo](https://youtu.be/nImzM_ngEoo) |
| 4 | The Evolution of Sex | [cHe_NfcuNi0](https://youtu.be/cHe_NfcuNi0) |
| 5 | How Did Life Begin on Earth? | [cUCLuya07vk](https://youtu.be/cUCLuya07vk) |
| 6 | Is There a Designer? The Design Argument Examined | [zzDfl6uG2tA](https://youtu.be/zzDfl6uG2tA) |
| 7 | A Reply to Agnivrat Naishthik | [VzEsYWh7gCI](https://youtu.be/VzEsYWh7gCI) |
| 8 | Is Darwin's Theory Wrong? | [FlWFqMPQ6bw](https://youtu.be/FlWFqMPQ6bw) |
| 9 | Proof of Beneficial Mutations | [yppWWMQnkN4](https://youtu.be/yppWWMQnkN4) |
| 10 | Can Scientists Create Life in the Lab? | [2n-V2e2hjfQ](https://youtu.be/2n-V2e2hjfQ) |
| 11 | Answering the Arya Samaj Critics | [ffB9_Ay7moI](https://youtu.be/ffB9_Ay7moI) |
| 12 | Answering the Critics of Abiogenesis | [OmXBZQ4Oiy8](https://youtu.be/OmXBZQ4Oiy8) |
| 13 | The Biggest Evidence of Evolution Hidden in DNA | [KLNKH8E51F0](https://youtu.be/KLNKH8E51F0) |
| 14 | Are Humans Still Evolving? | [mKILtzaE43Q](https://youtu.be/mKILtzaE43Q) |

The videos are in Hindi. The book is written in English from the full automatic captions of each video:

- Chapters 1, 3, 4, 7 and 11 use the captions of YouTube's English auto-dubbed audio track.
- The other nine chapters use the automatic Hindi captions.

Numbers, dates and names were checked against the original Hindi captions in every case.

Every chapter has:

- learning objectives;
- section-level timestamped links back to the video;
- TikZ/PGFPlots diagrams and charts;
- key-idea, note and case-study boxes;
- **correction** and **clarification** boxes where the video is wrong or simplifies;
- a summary, Q&A and exercises.

Some infographics are AI-generated illustrations. The debate chapters (7, 8, 11, 12) state each objection fairly before giving the video's reply. The book ends with a glossary.

## Credits

The videos, ideas and arguments belong to their creator, **Arpit Explains**. This is an independent study companion, not an official text. Corrections and clarifications, and any errors, are the editor's.

## Building locally

```bash
cd book
for i in 1 2 3; do pdflatex -interaction=nonstopmode Evolution-The-Complete-Course.tex; done
```

The build needs a full TeX Live installation (TeX Gyre fonts, pgfplots, tcolorbox, fontawesome5).

- `src/` holds the chapter sources (`chNN.tex`), the figure folders and the glossary.
- `tools/` holds the scripts that render the sources into `book/chapters/` (`render.py`, `assemble.py`) and run the QA checks (`qa.py`).
- `tools/shrink_pdf.py` makes a compressed copy of the PDF.

Raw captions, transcripts and video metadata are deliberately left out of the repository.
