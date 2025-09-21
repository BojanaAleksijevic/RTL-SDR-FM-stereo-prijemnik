import numpy as np
import scipy.signal as scs
from scipy.io.wavfile import write

#citanje podataka
# za podatak data1_2048000Hz  -> decimacija 8, pa 8
# za podatak data2_1024000Hz  -> decimacija 8, pa 4
# za podatak data3_1920000Hz  -> decimacija 10, pa 6


# promeniti u zavisnosti od ulaznog podatka:
data = np.fromfile('Data/data2_1024000Hz.dat', dtype=np.byte)
x = data[::2] + 1j*data[1::2]
fs = 1024000
decim1 = 8   # prva decimacija (pre FM demodulacije)
decim2 = 4   # druga decimacija



# prva decimacija i FM demodulacija
x = scs.decimate(x, decim1, ftype='fir')
fs_after1 = fs / decim1
x = 0.5 * np.angle(x[0:-1] * np.conj(x[1:]))


# MONO KOMPONENTA (L+R)
# izdvajanje mono komponente do 15 kHz
x_mono = scs.decimate(x, decim2, ftype='fir')  
fs_audio = fs / (decim1 * decim2)  # data1: fs = 2048000 / 64 = 32000 Hz


# STEREO KOMPONENTA (L-R)

# Stereo razlika (L-R) se nalazi na podnosiocu od 38 kHz.
# Nakon prve decimacije, ova komponenta se zbog aliasinga
# preslikava u niži frekvencijski opseg. To omogućava
# direktnu ekstrakciju množenjem sa kosinusoidom na 38 kHz
# u odnosu na fs_after1.

n = np.arange(len(x))
t = n / fs_after1

# Generisanje 38 kHz nosioca i translacija L-R komponente u bazni opseg
carrier = np.cos(2 * np.pi * 38000 * t)
x_stereo = x * carrier

# Niskopropusna filtracija (LPF) do 15 kHz za uklanjanje viših frekvencija
b = scs.firwin(101, 15000, fs=fs_after1)
x_stereo = np.convolve(x_stereo, b, mode='same')

# druga decimacija stereo signala
x_stereo = scs.decimate(x_stereo, decim2, ftype='fir')

# kombinovanje kanala
left = (x_mono + x_stereo) / 2
right = (x_mono - x_stereo) / 2

# stereo signal kao 2D matrica (N x 2)
stereo = np.vstack((left, right)).T
stereo = stereo / np.max(np.abs(stereo))

# upis u wav fajl (promeniti u zavisnosti od uzalnog podatka)
write('stereoData22.wav', int(fs_audio), stereo.astype(np.float32))

