import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter

fs = 500
step = 1/fs
x = np.arange(0,1,step)
y1 = np.sin(2 * np.pi * x * 5)
y2 = np.sin(2 * np.pi * x * 15)
y3 = np.sin(2 * np.pi * x * 30)
y = y1+y2+y3

#filter
order = 5
cutoff = 10
normal_cutoff = cutoff/(fs/2)
b, a = butter(order, normal_cutoff, btype="low")
y_filtered = lfilter(b,a,y)

#signal before and after filtering
plt.figure()
plt.xlabel("Time[s]")
plt.ylabel("Amplituda")
plt.title("Signal before and after filtering")
plt.plot(x,y,"r", label="Before filtering")
plt.plot(x,y_filtered,"b", label="After filtering")
plt.xlim(0,1)
plt.grid(True)
plt.legend()
plt.tight_layout()

#FFT
N = len(y)
polowa = N // 2
freqs = np.fft.fftfreq(N, step)
freqs_half = freqs[:polowa]
Xk = np.fft.fft(y)
Xk_filtered = np.fft.fft(y_filtered)
Mod_Xk = np.abs(Xk)
Mod_Xk_filtered = np.abs(Xk_filtered)

plt.figure()
plt.subplot(2,1,1)
plt.title("FFT of Raw Signal")
plt.ylabel("Amplitude")
plt.plot(freqs_half,Mod_Xk[:polowa])
plt.xlim(0,100)
plt.grid(True)

plt.subplot(2,1,2)
plt.title("FFT of Filtered Signal")
plt.xlabel("Frequency [Hz]")
plt.ylabel("Amplitude")
plt.plot(freqs_half,Mod_Xk_filtered[:polowa])
plt.xlim(0,100)
plt.ylim(0,max(Mod_Xk)*1.1)
plt.grid(True)
plt.tight_layout()

#change order
plt.figure()
for order in [2,5,10]:
    b, a = butter(order, cutoff/(fs/2), btype="low")
    y_filtered = lfilter(b,a,y)
    Xk_filtered = np.fft.fft(y_filtered)
    plt.plot(freqs_half,np.abs(Xk_filtered[:polowa]), label=f"order = {order}")
plt.title("FFT for different orders (cutoff = 10 Hz)")
plt.xlabel("Frequency [Hz]")
plt.ylabel("Amplitude")
plt.xlim(0,100)
plt.grid(True)
plt.legend()
plt.tight_layout()

#change cutoff
plt.figure()
order = 5
for cutoff in [10,20,40]:
    b, a = butter(order, cutoff/(fs/2), btype="low")
    y_filtered = lfilter(b,a,y)
    Xk_filtered = np.fft.fft(y_filtered)
    plt.plot(freqs_half,np.abs(Xk_filtered[:polowa]), label=f"cutoff = {cutoff} Hz")
plt.title("FFT for different cutoffs (order = 5)")
plt.xlabel("Frequency [Hz]")
plt.ylabel("Amplitude")
plt.xlim(0,100)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
