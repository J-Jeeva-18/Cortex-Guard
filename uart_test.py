
import serial
import time

PORT = "COM5"
BAUD = 115200

try:
    with serial.Serial(PORT, BAUD, timeout=1) as ser:
        print(f"Connected to {PORT} at {BAUD} baud")
        print("Listening for STM32 messages for 10 seconds...\n")

        start = time.time()
        received = False

        while time.time() - start < 10:
            line = ser.readline().decode("utf-8", errors="replace").strip()

            if line:
                print(line)
                received = True

        if not received:
            print("\nNo messages received. Check STM32 UART transmission.")

except serial.SerialException as e:
    print(f"Serial port error: {e}")
