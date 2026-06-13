"""
FIFA 2026 World Cup Simulation Game
Manager's Guide to Tournament Success

This simulation demonstrates loop control statements:
- while loop: Main tournament progression
- break: Exit when tournament is won or lost
- continue: Skip to next iteration under certain conditions
- pass: Placeholder for future features
"""

import random


class TeamManager:
    """Manages football team throughout the tournament"""
    
    def __init__(self):
        self.manager_name = "Joyce Nalumansi"
        self.team_name = "Uganda"
        self.morale = 80
        self.strength = 85
        self.injuries = 0
        self.wins = 0
        self.losses = 0
        self.draws = 0
        self.goals_for = 0
        self.goals_against = 0
        self.tournament_round = "Pre-Tournament"
        self.eliminated = False
    
    def display_team_status(self):
        """Display current team statistics"""
        print("\n" + "="*60)
        print(f"TEAM STATUS - {self.tournament_round}")
        print("="*60)
        print(f"Morale:      {self.morale}/100")
        print(f"Strength:    {self.strength}/100")
        print(f"Injuries:    {self.injuries}")
        print(f"Record:      W:{self.wins} D:{self.draws} L:{self.losses}")
        print(f"Goals:       For: {self.goals_for} | Against: {self.goals_against}")
        print("="*60)
    
    def play_match(self, opponent, match_type="Group"):
        """Simulate a match with outcome affected by team stats"""
        # Calculate team's performance rating
        performance = (self.strength + self.morale) / 2 - (self.injuries * 5)
        
        # Opponent skill varies by match type
        opponent_strength = {
            "Group": random.randint(70, 85),
            "Round of 16": random.randint(75, 88),
            "Quarter-final": random.randint(78, 90),
            "Semi-final": random.randint(80, 92),
            "Final": random.randint(82, 95)
        }
        
        opp_skill = opponent_strength.get(match_type, 80)
        
        # Determine match outcome
        match_variance = random.randint(-10, 10)
        our_score = max(0, random.randint(0, 3) + (performance // 30))
        opp_score = max(0, random.randint(0, 3) + (opp_skill // 30))
        
        # Add some randomness
        if performance + match_variance > opp_skill:
            our_score += 1
        elif opp_skill + match_variance > performance:
            opp_score += 1
        
        # Update statistics
        self.goals_for += our_score
        self.goals_against += opp_score
        
        # Update record
        if our_score > opp_score:
            self.wins += 1
            result = "WIN"
            self.morale = min(100, self.morale + 10)
        elif our_score < opp_score:
            self.losses += 1
            result = "LOSS"
            self.morale = max(0, self.morale - 15)
        else:
            self.draws += 1
            result = "DRAW"
            self.morale = max(0, self.morale - 5)
        
        print(f"\n🏟️  {match_type} Match vs {opponent}")
        print(f"   Final Score: {self.team_name} {our_score} - {opp_score} {opponent}")
        print(f"   Result: {result}")
        
        return result
    
    def training_session(self):
        """Improve team strength and morale through training"""
        print("\n🏋️ TRAINING SESSION")
        training_type = input(
            "Choose training focus:\n"
            "1. Intensive Training (↑ Strength, ↓ Morale, risk injury)\n"
            "2. Recovery Session (↑ Morale, → Strength)\n"
            "3. Tactical Drills (→ Strength, ↑ Morale)\n"
            "Enter 1-3: "
        ).strip()
        
        if training_type == "1":
            self.strength = min(100, self.strength + 8)
            self.morale = max(0, self.morale - 5)
            if random.random() < 0.3:
                self.injuries += 1
                print("⚠️ Player injury during intensive training!")
            print("✓ Strength improved")
        elif training_type == "2":
            self.morale = min(100, self.morale + 12)
            print("✓ Team morale boosted")
        elif training_type == "3":
            self.strength = min(100, self.strength + 4)
            self.morale = min(100, self.morale + 6)
            print("✓ Balanced training completed")
        else:
            print("⚠️ Invalid choice, skipping training")
            # Placeholder for future validation feature
            pass
    
    def friendly_match(self):
        """Play a friendly match to build confidence"""
        print("\n🤝 FRIENDLY MATCH")
        opponents = ["Spain", "Germany", "France", "Brazil", "Argentina"]
        opponent = random.choice(opponents)
        
        result = self.play_match(opponent, "Friendly")
        
        if result == "WIN":
            self.morale = min(100, self.morale + 8)
            print("✓ Confidence boost!")
        else:
            self.morale = max(0, self.morale - 8)
            print("⚠️ Confidence takes a hit")
    
    def recovery_day(self):
        """Reduce injuries and recover morale"""
        print("\n🏥 RECOVERY & REHABILITATION")
        reduced_injuries = min(self.injuries, random.randint(1, 2))
        self.injuries = max(0, self.injuries - reduced_injuries)
        self.morale = min(100, self.morale + 5)
        print(f"✓ {reduced_injuries} player(s) recovered")
        print(f"✓ Injuries remaining: {self.injuries}")


def run_tournament():
    """Main tournament simulation"""
    team = TeamManager()
    
    print("\n" + "="*60)
    print("🏆 FIFA WORLD CUP 2026 - TEAM MANAGER SIMULATOR 🏆")
    print("="*60)
    print(f"\nWelcome, Manager Joyce Nalumansi!")
    print("Lead Uganda to World Cup glory!")
    print("Your decisions will affect: Morale, Strength, and Injuries\n")
    
    # PHASE 1: PRE-TOURNAMENT PREPARATION
    print("\n" + "▶"*30)
    print("PHASE 1: PRE-TOURNAMENT PREPARATION (2 weeks)")
    print("▶"*30)
    
    prep_day = 1
    while prep_day <= 3:
        print(f"\n📅 Preparation Day {prep_day}")
        team.display_team_status()
        
        choice = input(
            "\nWhat would you like to do?\n"
            "1. Training Session\n"
            "2. Friendly Match\n"
            "3. Recovery Day\n"
            "4. Continue to Group Stage\n"
            "Enter 1-4: "
        ).strip()
        
        if choice == "1":
            team.training_session()
        elif choice == "2":
            team.friendly_match()
        elif choice == "3":
            team.recovery_day()
        elif choice == "4":
            print("\n✓ Moving to Group Stage...")
            break  # Exit prep loop, move to group stage
        else:
            print("⚠️ Invalid choice, skipping to next day")
            # Placeholder for future advanced menu feature
            pass
        
        prep_day += 1
    
    # PHASE 2: GROUP STAGE
    print("\n" + "▶"*30)
    print("PHASE 2: GROUP STAGE MATCHES (3 matches)")
    print("▶"*30)
    
    group_opponents = ["Netherlands", "Senegal", "Mexico"]
    match_num = 1
    
    for opponent in group_opponents:
        print(f"\n\n📍 GROUP STAGE - MATCH {match_num}/3")
        team.tournament_round = f"Group Stage - Match {match_num}"
        team.display_team_status()
        
        # Check if team is in bad condition
        if team.morale < 30 or team.strength < 40:
            print("\n⚠️ Team morale/strength critically low!")
            recovery_choice = input("Delay match for recovery? (y/n): ").strip().lower()
            if recovery_choice == "y":
                team.recovery_day()
                # continue goes to next iteration of loop
                continue
        
        input("\nPress Enter to start match...")
        result = team.play_match(opponent, "Group")
        
        if result == "LOSS":
            team.morale = max(0, team.morale - 10)
        
        match_num += 1
    
    # Check group stage qualification
    if team.wins < 1:
        print("\n" + "❌"*30)
        print("TOURNAMENT ENDED: Uganda failed to advance from Group Stage")
        print(f"Final Record: W:{team.wins} D:{team.draws} L:{team.losses}")
        print("❌"*30)
        # break exits the tournament early
        return
    
    # PHASE 3: KNOCKOUT STAGES
    print("\n" + "▶"*30)
    print("PHASE 3: KNOCKOUT STAGES")
    print("▶"*30)
    
    knockout_matches = [
        ("Round of 16", "Belgium"),
        ("Quarter-final", "France"),
        ("Semi-final", "Brazil"),
        ("Final", "Germany")
    ]
    
    for stage, opponent in knockout_matches:
        team.tournament_round = stage
        
        print(f"\n\n📍 {stage.upper()}")
        team.display_team_status()
        
        # Check if team has injury issues
        if team.injuries >= 4:
            print("\n⚠️ Too many injuries! This could be critical.")
            rest_choice = input("Would you like to rest players? (y/n): ").strip().lower()
            if rest_choice == "y":
                team.recovery_day()
                # Injuries reduced, prepare for match
                pass  # Placeholder for injury assessment system
        
        input(f"\nPress Enter to start {stage}...")
        result = team.play_match(opponent, stage)
        
        if result == "LOSS":
            print("\n" + "❌"*30)
            print(f"TOURNAMENT ENDED: Uganda eliminated in {stage}")
            print(f"Final Record: W:{team.wins} D:{team.draws} L:{team.losses}")
            print(f"Goals: {team.goals_for} for, {team.goals_against} against")
            print("❌"*30)
            # break exits tournament loop
            break
        elif result == "DRAW":
            print("\n⚠️ Extra Time and Penalties will decide!")
            if random.random() < 0.5:
                print("😞 Lost in penalties!")
                print("\n" + "❌"*30)
                print(f"TOURNAMENT ENDED: Uganda lost in {stage} Penalties")
                print(f"Final Record: W:{team.wins} D:{team.draws} L:{team.losses}")
                print("❌"*30)
                break
            else:
                print("🎉 Won in penalties!")
                team.wins += 1
                team.morale = 100
        else:
            # Win in regular time
            team.morale = min(100, team.morale + 15)
            if stage != "Final":
                print(f"✓ Advancing to next stage!")
                # continue would go to next iteration, but we want to continue through all stages
    
    # Check if team won the tournament (passed all knockout stages)
    if team.wins >= 4:
        print("\n" + "🏆"*30)
        print("🏆 UGANDA WINS THE WORLD CUP 2026! 🏆")
        print("🏆"*30)
        print(f"\n🎊 Congratulations, Manager!")
        print(f"Final Record: W:{team.wins} D:{team.draws} L:{team.losses}")
        print(f"Goals Scored: {team.goals_for}")
        print(f"Goals Conceded: {team.goals_against}")
        print(f"Goal Difference: +{team.goals_for - team.goals_against}")
        print(f"Final Team Morale: {team.morale}/100")


def main():
    """Entry point of the program"""
    while True:
        run_tournament()
        
        play_again = input("\n\nWould you like to manage another tournament? (y/n): ").strip().lower()
        if play_again != "y":
            print("\nThank you for managing! Goodbye!")
            break  # Exit the main loop


if __name__ == "__main__":
    main()
