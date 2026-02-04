"""
Simple serial communication script for BLESense_Transfer Arduino project.
This demonstrates basic bidirectional communication:
- PC sends "Hello World\n" to Arduino
- Arduino responds with two float values (π and e)

This script uses the Common/py_serial module which is compatible with
the lib_serial protocol used in Chapter 4-14 Arduino projects.
"""

import sys
import os
import numpy as np

# Add parent directories to path to import Common module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from Common import py_serial


def main():
    """Main demonstration program"""
    # Configure COM port (change this to match your system)
    # Windows: 'COM3', 'COM4', etc.
    # macOS: '/dev/cu.usbmodem14201' or similar
    # Linux: '/dev/ttyACM0' or '/dev/ttyUSB0'

    PORT = '/dev/cu.usbmodem834201'  # ⚠️ CHANGE THIS TO YOUR ARDUINO PORT

    print("=" * 60)
    print("BLESense_Transfer - PC Communication Script")
    print("=" * 60)
    print()

    # Initialize serial communication
    py_serial.SERIAL_Init(PORT)

    try:
        iteration = 1
        while True:
            print(f"--- Iteration {iteration} ---")

            # Wait for Arduino to request data (sends 'STR' header)
            rqType, _, _ = py_serial.SERIAL_PollForRequest()

            if rqType == py_serial.MCU_READS:
                # Arduino is requesting data from PC
                # Prepare "Hello World\n" message as numpy array
                message = np.frombuffer(b"Hello World\n", dtype=np.uint8)
                print(f"Sending: {message.tobytes().decode().strip()}")
                py_serial.SERIAL_Write(message)

            # Wait for Arduino to send response (sends 'STW' header)
            rqType, _, _ = py_serial.SERIAL_PollForRequest()

            if rqType == py_serial.MCU_WRITES:
                # Arduino is sending data to PC
                received_data = py_serial.SERIAL_Read()

                # Display the mathematical constants
                if len(received_data) == 2:
                    print(f"Mathematical constants received:")
                    print(f"  π (pi) = {received_data[0]:.10f}")
                    print(f"  e (Euler's number) = {received_data[1]:.10f}")

            print()
            print("-" * 60)
            print()

            iteration += 1

    except KeyboardInterrupt:
        print("\nExiting (Ctrl+C pressed)...")
    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
