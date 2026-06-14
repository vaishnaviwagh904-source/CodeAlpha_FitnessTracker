import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

notes = [60, 62, 64, 65, 67, 69, 71]

sequence_length = 3

X = []
y = []

for i in range(len(notes)-sequence_length):
    X.append(notes[i:i+sequence_length])
    y.append(notes[i+sequence_length])

X = np.array(X)
y = np.array(y)

X = X.reshape((X.shape[0], X.shape[1], 1))

model = Sequential()
model.add(LSTM(128, input_shape=(X.shape[1], 1)))
model.add(Dense(128, activation='relu'))
model.add(Dense(128))

model.compile(loss='mse', optimizer='adam')

model.fit(X, y, epochs=50)

prediction = model.predict(X[:1])

print("Generated Note:", prediction)