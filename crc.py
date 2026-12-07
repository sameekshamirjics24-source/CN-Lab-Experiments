
def crc_ccitt(data):
    crc = 0xFFFF
    polynomial = 0x1021

    for bit in data:
        top_bit = (crc >> 15) & 1
        crc = (crc << 1) & 0xFFFF

        if top_bit ^ int(bit):
            crc ^= polynomial

    return crc


data = input("Enter binary data: ")

if not data or any(bit not in "01" for bit in data):
    print("Invalid binary input")
else:
    crc = crc_ccitt(data)

    crc_bits = format(crc, '016b')

    codeword = data + crc_bits

    print("Original Data:", data)
    print("CRC:", crc_bits)
    print("Transmitted Codeword:", codeword)

    received = input("\nEnter received codeword: ")

    if len(received) != len(codeword) or any(bit not in "01" for bit in received):
        print("Invalid received codeword")
    else:
        received_data = received[:-16]
        received_crc = received[-16:]

        calculated_crc = format(crc_ccitt(received_data), '016b')

        print("Received CRC:", received_crc)
        print("Calculated CRC:", calculated_crc)

        if calculated_crc == received_crc:
            print("No error detected")
        else:
            print("Error detected in transmission")
