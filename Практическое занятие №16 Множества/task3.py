server_A = set(input('Файлы на первом сервере: ').split())
server_B = set(input('Файлы на втором сервере: ').split())

general = server_A & server_B
lost = server_A - server_B

print(f'Общие: {sorted(general)}')
print(f'Потерянные: {sorted(lost)}')