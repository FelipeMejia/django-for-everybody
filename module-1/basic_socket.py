import socket

# Make the phone
mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Dial the phone
mysock.connect(("data.pr4e.org", 80))

# Say hi!
cmd = "GET http://data.pr4e.org/page1.htm HTTP/1.0\r\n\r\n".encode()
mysock.send(cmd)

# Listen the other side
full_data = ""
while True:
    data = mysock.recv(512)
    if len(data) < 1:
        break
    full_data += data.decode()
    if "\r\n\r\n" in full_data:
        print("Headers ended at index:", full_data.index("\r\n\r\n"))
        break

print(full_data[: full_data.index("\r\n\r\n")])

# Hang the phone
mysock.close()
