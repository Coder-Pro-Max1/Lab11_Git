student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))
number_of_backup_copies = int(input("Enter number of backup copies: "))

total_mb = file_count * average_size_mb
total_gb = total_mb / 1024
# multiply by 8 to convert megabytes to megabits
total_megabits = total_mb * 8
# time = data size divided by upload speed
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60
transfer_hours = transfer_minutes / 60
total_backup_mb = total_mb * number_of_backup_copies
total_backup_gb = total_backup_mb / 1024

print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", round(total_gb,2))
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Ideal transfer time (hours):", round(transfer_hours, 2))
print("Storage needed for backups (MB):", total_backup_mb)
print("Storage needed for backups (GB):", total_backup_gb)
