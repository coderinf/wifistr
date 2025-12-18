import pandas as pd
import sklearn

df = pd.read_csv("wifi_synthetic_dataset.csv")
df.fillna(0, inplace=True)

# Encode categorical features
df['band'] = df['band'].map({'2.4 GHz':0, '5 GHz':1})
df['scenario_label'] = df['scenario'].map({'normal':0,'weak_signal':1,'interference':2,'congested':3})

# Optional: scale features
from sklearn.preprocessing import MinMaxScaler
scaler = MinMaxScaler()
df[['rssi_dbm','latency_ms','tcp_down_mbps','tcp_up_mbps','udp_jitter_ms','udp_loss_pct']] = scaler.fit_transform(
    df[['rssi_dbm','latency_ms','tcp_down_mbps','tcp_up_mbps','udp_jitter_ms','udp_loss_pct']]
)

from sklearn.model_selection import train_test_split

X = df[['rssi_dbm','latency_ms','tcp_down_mbps','tcp_up_mbps','udp_jitter_ms','udp_loss_pct','band','channel']]
y = df['scenario_label']  # for classification

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

y_pred = clf.predict(X_test)
print(classification_report(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))

import seaborn as sns
import matplotlib.pyplot as plt

# Scatter plot of RSSI vs TCP Downlink by scenario
sns.scatterplot(data=df, x='rssi_dbm', y='tcp_down_mbps', hue='scenario')
plt.title('RSSI vs TCP Downlink Speed by Scenario')
plt.savefig('rssi_tcp_scatter.png')
plt.show()

# Confusion Matrix Heatmap
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['normal','weak_signal','interference','congested'], yticklabels=['normal','weak_signal','interference','congested'])
plt.title('Confusion Matrix')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.savefig('confusion_matrix.png')
plt.show()

# Feature Importance Plot
feature_names = X.columns
importances = clf.feature_importances_
plt.figure(figsize=(10,6))
plt.barh(feature_names, importances)
plt.title('Feature Importances')
plt.xlabel('Importance')
plt.savefig('feature_importances.png')
plt.show()

# Boxplot of Latency by Scenario
plt.figure(figsize=(10,6))
sns.boxplot(data=df, x='scenario', y='latency_ms')
plt.title('Latency Distribution by Scenario')
plt.savefig('latency_boxplot.png')
plt.show()

# Histogram of RSSI by Scenario
plt.figure(figsize=(10,6))
for scenario in df['scenario'].unique():
    subset = df[df['scenario'] == scenario]
    plt.hist(subset['rssi_dbm'], alpha=0.5, label=scenario, bins=20)
plt.title('RSSI Distribution by Scenario')
plt.xlabel('RSSI (dBm)')
plt.ylabel('Frequency')
plt.legend()
plt.savefig('rssi_histogram.png')
plt.show()

