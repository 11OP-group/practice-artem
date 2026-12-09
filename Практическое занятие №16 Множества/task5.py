server_1 = set(input('IP на первом сервере: ').split())
server_2 = set(input('IP на втором сервере: ').split())
server_3 = set(input('IP на третьем серверев: ').split())

all_ips = server_1 | server_2 | server_3
general = server_1 & server_2 & server_3

result = all_ips - general

print(f'Подозрительные IP: {sorted(result)}')