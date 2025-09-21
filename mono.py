import numpy as np
import scipy.signal as scs
from scipy.io.wavfile import write

#citanje podataka
# za podatak data1_2048000Hz  -> decimacija 8, pa 8
# za podatak data2_1024000Hz  -> decimacija 8, pa 4
# za podatak data3_1920000Hz  -> decimacija 10, pa 6

data = np.fromfile('Data/data1_2048000Hz.dat', dtype = np.byte)
# po 8 bita - realni i imaginarni deo
x = data[::2] + 1j*data[1::2]
fs = 2048000 # promeniti u zavisnosti od podataka

# FM modulacija
x = scs.decimate(x, 8, ftype='fir')


x = 0.5 * np.angle(x[0:-1] * np.conj(x[1:]))


x = scs.decimate(x, 8, ftype='fir')
# ucestanost odmeravanja spustena 8x8 puta
# i propustena do 16kHz (dakle mono signal)

# taj mono signal se salje ka zvucnoj kartici:
x = x / max(abs(x))
write('monoData1.wav', 32000, x)
!play monoData1.wav
