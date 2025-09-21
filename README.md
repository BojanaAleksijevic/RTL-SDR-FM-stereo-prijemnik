# RTL-SDR-FM-stereo-prijemnik

Ovaj projekat prikazuje proces demodulacije FM signala i izdvajanja audio informacija u mono i stereo formatu korišćenjem *Python-a*. Kao ulazni podaci su korisceni zadati podaci sa moodle portala.

---

## Sadrzaj
- mono.py – Python skripta za izdvajanje mono komponente (L+R)
- stereo.py – Python skripta za izdvajanje stereo komponente (L-R) i formiranje levog i desnog kanala
- OutputData – direktorijum sa izlaznim podacima
    - monoData1.wav, monoData2.wav, monoData3.wav – dobijeni mono audio fajlovi
    - stereoData1.wav, stereoData2.wav, stereoData3.wav – dobijeni stereo audio fajlovi

## Spektar FM signala
![Spektar FM signala](prilog.png)

Na slici su prikazane komponente FM stereo signala:

- Mono audio (L+R): do 15 kHz
- Pilot ton: 19 kHz
- Stereo (L-R): oko 38 kHz
- RDS podaci: oko 57 kHz
