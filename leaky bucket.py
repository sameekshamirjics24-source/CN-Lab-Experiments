
bucket_size = 10
output_rate = 3
bucket_content = 0

n = int(input("Enter number of packets: "))

for i in range(n):
    packet_size = int(input(f"Enter size of packet {i + 1}: "))

    if packet_size + bucket_content <= bucket_size:
        bucket_content += packet_size
        print("Packet", i + 1, "accepted")
    else:
        print("Packet", i + 1, "dropped")

    print("Bucket content:", bucket_content)

    if bucket_content >= output_rate:
        bucket_content -= output_rate
        print("Transmitted:", output_rate)
    else:
        print("Transmitted:", bucket_content)
        bucket_content = 0

    print("Remaining in bucket:", bucket_content)
    print("-------------------------")

print("Packets processed successfully")
