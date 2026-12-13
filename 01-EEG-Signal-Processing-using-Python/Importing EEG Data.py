import mne
import numpy as np
file_path= r"C:\Users\BEST\Desktop\Python projects\EEG_A.edf" #The r tells Python to treat the backslashes as literal characters.
Raw_Data=mne.io.read_raw_edf(file_path)

#Number of the signal channels
signal_n=Raw_Data.info['nchan']

#Sampling rate
Sampling_rate=Raw_Data.info['sfreq']

#Retrive channels name
Channel_names=[]
for i in range(signal_n):
    Channel_names.append(Raw_Data.ch_names[i])

#Read signal from all channels
signals = np.zeros((signal_n, Raw_Data.n_times))  
for i in range(signal_n):  # or You can extract all channels at once without a loop, signals = Raw_Data.get_data()
    signals[i, :]=Raw_Data.get_data(picks=[i])

#Close the raw object to release resources
Raw_Data.close()

#Printing all the info's
print(f"Number of ch: {signal_n}")
print(f"Sampling rate: {Sampling_rate}")
print(f"Channel names: {Channel_names}")
print(f"Signals Shape{signals.shape}")