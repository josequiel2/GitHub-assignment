
# WARNING: this code is terrible on purpose. your job is to fix it.

logs = [
    "INFO user=alice action=login",
    "INFO user=bob action=login",
    "WARNING user=alice action=failed_login",
    "WARNING user=alice action=failed_login",
    "WARNING user=alice action=failed_login",
    "INFO user=alice action=login",
    "ERROR user=bob action=access_denied",
    "WARNING user=bob action=failed_login",
    "ERROR user=bob action=access_denied",
    "BROKEN LOG ENTRY",
    "INFO action=login",
    "WARNING user=carol action=failed_login"
]

total = 0
info = 0
warn = 0
error = 0

users = set()
failed = {}
denied = {}

def get_user(line):
    if "user=" not in line:
        return None
    try:
        return line.split("user=")[1].split(" ")[0]
    except IndexError:
        return None
    # returns username but crashes sometimes
    

def get_level(line):
    if line.startswith ("INFO"):
        return "INFO"
    if line.startswith ("WARNING"):
        return "WARNING"
    if line.startswith ("ERROR"):
        return "ERROR"
    return None

for line in logs:
    lvl = get_level(line)
    if not lvl:
        continue
    
    total += 1

    if lvl == "INFO":
        info += 1
    elif lvl == "WARNING":
        warn += 1
    elif lvl == "ERROR":
        error += 1

    user = get_user(line)
    if user:
        users.add(user)

    if "failed_login" in line:
        failed[user] = failed.get(user, 0) + 1

    if "access_denied" in line:
        denied[user] = denied.get(user, 0) + 1

print("CLEAN SUMMARY REPORT:")
print(f"TOTAL EVENTS: {total}")
print(f"INFO: {info}")
print("WARNING: {warn}")
print("ERROR: {error}")

print("\nUsers detected:")
for u in sorted(users):
    print(u)

print("SUSPICIOUS USERS:")

found = False

for u in sorted(users):
    if failed.get(u, 0) >= 3:
        print(f"{u}: BRUTE_FORCE_SUSPECT ({failed[u]} failed logins")
        found = True
    if denied.get(u, 0) >= 2:
        print(f"{u}: PRIVILEGE_ISSUE ({denied[u]} access denied events)")
        found = True
        
if not found:
    print("None")