ign = input("In-game name (IGN): ")
rank = input("Current rank: ")

heroes = {
    1: ("Layla",   "Marksman"),
    2: ("Tigreal", "Tank"),
    3: ("Gusion",  "Assassin"),
    4: ("Kagura",  "Mage"),
    5: ("Chou",    "Fighter")
}
print("\n=========================================")
print("     MOBILE LEGENDS -- HERO ROSTER")
print("=========================================")

for num, (name, role) in heroes.items():
    print(f" {num}. {name:<10} [{role}]")
print("=========================================")

matches = []
wins = 0
losses = 0

for i in range(1, 5):
    print(f"\n--- MATCH {i} ---")
    hero_num = int(input("Hero number (0 to skip): "))
    
    if hero_num == 0:
        continue
    if hero_num not in heroes:
        print("Invalid hero number. Skipping match.")
        continue

    kills = int(input("Kills: "))
    deaths = int(input("Deaths: "))
    assists = int(input("Assists: "))
    result = input("Result (W/L): ").upper()

    d = deaths if deaths != 0 else 1
    kda = (kills + assists) / d

    
    if kda >= 5 and result == 'W': 
        tag = "DOMINATION!"
    elif kda >= 5 and result == 'L':
        tag = "Carried Hard"
    elif kda < 5 and result == 'W':
        tag = "Team Effort"
    else:
        tag = "Better Luck Next Game"

    
    if result == 'W':
        wins += 1
    elif result == 'L':
        losses += 1

    
    matches.append({
        "match_no": len(matches) + 1,
        "hero": heroes[hero_num][0],
        "kda": kda,
        "result": result,
        "tag": tag
    })


total = len(matches)
win_rate = int((wins / total) * 100) if total > 0 else 0

best_match = max(matches, key=lambda x: x["kda"]) if matches else None

print("\n=========================================")
print("           MATCH LOG SUMMARY")
print("=========================================")
print(f"IGN  : {ign}")
print(f"Rank : {rank}\n")

for m in matches:
    print(f"[{m['match_no']}] {m['hero']} | KDA: {m['kda']:.2f} | {m['result']} | {m['tag']}")

print("\n-----------------------------------------")
print(f"Record   : {wins}W - {losses}L")
print(f"Win Rate : {win_rate}%")

if best_match:
    print(f"Best Match: [{best_match['match_no']}] {best_match['hero']} "
          f"with KDA {best_match['kda']:.2f}")

print("=========================================")
