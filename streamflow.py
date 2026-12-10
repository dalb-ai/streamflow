import matplotlib.pyplot as plt
import numpy as np

data_provo = np.genfromtxt(
    'June-2021-Provo-River-Streamflow-Rates (1).csv',
    delimiter=',',
    dtype=str,
    skip_header=1
)

x_provo = data_provo[:, 0]
y_1_provo = data_provo[:, 1].astype(float)
y_2_provo = data_provo[:, 2].astype(float)
y_3_provo = data_provo[:, 3].astype(float)
y_4_provo = data_provo[:, 4].astype(float)
y_5_provo = data_provo[:, 5].astype(float)

plt.figure(figsize=(12, 6))
plt.plot(x_provo, y_1_provo, label='Site 10163000', linewidth=1.5)
plt.plot(x_provo, y_2_provo, label='Site 10155200', linewidth=1.5)
plt.plot(x_provo, y_3_provo, label='Site 10155500', linewidth=1.5)
plt.plot(x_provo, y_4_provo, label='Site 10154200', linewidth=1.5)
plt.plot(x_provo, y_5_provo, label='Site 10155000', linewidth=1.5)

plt.title('Provo River Streamflow Rates (June 2021)', fontsize=14)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Flow Rate (cfs)', fontsize=12)
plt.xticks(x_provo[::5], rotation=45)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()
