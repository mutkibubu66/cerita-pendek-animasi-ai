"""Cerita Pendek Terbaik untuk Animasi AI — u-coral-stork-91.

Program sederhana: menulis satu cerita pendek berbahasa Indonesia
ke /output/entry.txt (UTF-8). Hanya memakai pustaka standar Python.
"""

import os

STORY = (
    "Di atap rumahnya di Yogyakarta, Mbah Sastro yang berusia tujuh puluh dua "
    "tahun menambal layang-layang yang sobek. Jarinya yang keriput menarik "
    "benang, jarumnya menari di antara kertas warna.\n\n"
    "Sore itu Kirana, sembilan tahun, datang membawa layang-layang kakeknya "
    "yang sobek di tengah. \"Kakekku yang membuat ini,\" katanya pelan, "
    "sambil memegang sayap kertasnya yang koyak.\n\n"
    "Mbah Sastro membuka kotak kayu tua. Di dalamnya tersimpan surat-surat "
    "lama. Ia memotong secarik kertas dari sebuah surat, menempelkannya pada "
    "sobekan itu, lalu mengikat simpul terakhir dengan hati-hati.\n\n"
    "Senja turun, langit membara jingga. Kirana berlari di lapangan, "
    "layang-layang itu melesat naik, menukik, lalu menarik kuat ke arah "
    "awan. Angin berdesir, dan sekilas ia mendengar tawa kakeknya.\n\n"
    "Tali itu mengendur. Layang-layang turun perlahan, melayang, dan "
    "mendarat lembut di tangannya. Utuh. Miliknya."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)
        f.write("\n")


if __name__ == "__main__":
    main()
