
import time
import serial

PORT = "COM5"
BAUD_RATE = 115200

print("CortexGuard STM32 Serial Test")
print(f"Connecting to {PORT} at {BAUD_RATE} baud...")

try:
    with serial.Serial(
        port=PORT,
        baudrate=BAUD_RATE,
        timeout=2,
    ) as ser:
        print(f"Connected to {PORT}.")
        print("Waiting for STM32 messages...")
        print("Press Ctrl+C to stop.\n")

        while True:
            raw_data = ser.readline()

            if raw_data:
                message = raw_data.decode(
                    "utf-8", errors="replace"
                ).strip()

                if message:
                    print(
                        time.strftime("%H:%M:%S"),
                        "| STM32:",
                        message,
                    )

except serial.SerialException as error:
    print("\nSerial connection error:", error)
    print("Check that COM5 exists and is not in use.")

except KeyboardInterrupt:
    print("\nSerial test stopped.")
