import random

def hangman_with_proper_hints():
    """Hangman game with both 'hint' and 'show' commands"""
    
    # Word list with categories
    word_categories = {
        "animals": ["cat", "dog", "lion", "bear", "frog", "fish", "bird", "wolf"],
        "fruits": ["apple", "grape", "mango", "lemon", "berry", "melon", "peach"],
        "colors": ["red", "blue", "pink", "gray", "cyan", "teal", "gold"],
        "sports": ["golf", "tennis", "soccer", "hockey", "cricket", "rugby"]
    }
    
    # Choose a random category and word
    category = random.choice(list(word_categories.keys()))
    secret_word = random.choice(word_categories[category]).lower()
    
    guessed = ['_'] * len(secret_word)
    lives = 6
    tried_letters = []
    hints_used = 0
    max_hints = 3
    
    print("🎮 HANGMAN WITH HINTS 🎮")
    print("="*40)
    print("COMMANDS:")
    print("• Type a letter to guess")
    print("• Type 'hint' for a clue")
    print("• Type 'show' to reveal a letter")
    print("• Type 'quit' to exit")
    print("="*40)
    
    while '_' in guessed and lives > 0:
        print("\n" + "="*40)
        print(f"Lives: {'❤️' * lives} ({lives})")
        print(f"Hints left: {max_hints - hints_used}")
        print(f"Word: {' '.join(guessed)}")
        
        if tried_letters:
            print(f"Letters tried: {', '.join(sorted(tried_letters))}")
        
        user_input = input("\nYour guess (or 'hint'/'show'/'quit'): ").lower().strip()
        
        # Handle special commands
        if user_input == 'quit':
            print(f"\nGame ended. The word was: {secret_word}")
            return
            
        elif user_input == 'hint':
            if hints_used >= max_hints:
                print("❌ No more hints available!")
                continue
                
            hints_used += 1
            print(f"\n💡 HINT #{hints_used}:")
            
            if hints_used == 1:
                print(f"   Category: {category}")
            elif hints_used == 2:
                print(f"   Word length: {len(secret_word)} letters")
                print(f"   First letter: '{secret_word[0]}'")
            elif hints_used == 3:
                vowels = [v for v in 'aeiou' if v in secret_word]
                if vowels:
                    print(f"   Contains vowels: {', '.join(vowels)}")
                else:
                    print(f"   No vowels in this word")
            
            input("\nPress Enter to continue...")
            continue
            
        elif user_input == 'show':
            if hints_used >= max_hints:
                print("❌ No more hints available! Use your lives to guess.")
                continue
                
            # Find positions with missing letters
            missing_positions = [i for i, letter in enumerate(guessed) if letter == '_']
            
            if not missing_positions:
                print("No letters left to reveal!")
                continue
                
            # Choose a random missing letter to reveal
            reveal_pos = random.choice(missing_positions)
            revealed_letter = secret_word[reveal_pos]
            guessed[reveal_pos] = revealed_letter
            hints_used += 1
            
            print(f"✨ Revealed: Letter '{revealed_letter}' at position {reveal_pos + 1}")
            print(f"   Word is now: {' '.join(guessed)}")
            print(f"   Hints used: {hints_used}/{max_hints}")
            
            input("\nPress Enter to continue...")
            continue
        
        # Handle letter guess
        if len(user_input) != 1:
            print("Please enter ONE letter or a command!")
            continue
            
        if not user_input.isalpha():
            print("Please enter a letter (a-z)!")
            continue
            
        if user_input in tried_letters:
            print(f"You already tried '{user_input}'!")
            continue
            
        tried_letters.append(user_input)
        
        if user_input in secret_word:
            # Update all positions where this letter appears
            positions = []
            for i, letter in enumerate(secret_word):
                if letter == user_input:
                    guessed[i] = user_input
                    positions.append(str(i + 1))
            
            print(f"✅ Correct! '{user_input}' appears at position(s): {', '.join(positions)}")
            
            # If this was the last letter, show special message
            if '_' not in guessed:
                print(f"\n🎉 COMPLETE! Final word: {' '.join(secret_word)}")
        else:
            lives -= 1
            print(f"❌ Wrong! No '{user_input}' in the word")
            
            # Give encouragement
            if lives <= 2:
                print(f"   💡 Low on lives! Try using 'hint' for help")
    
    # Game over
    print("\n" + "="*40)
    if '_' not in guessed:
        print(f"🏆 YOU WIN!")
        print(f"The word was: {secret_word}")
        print(f"Category: {category}")
    else:
        print(f"💀 GAME OVER")
        print(f"The word was: {secret_word}")
        print(f"Category: {category}")
        print(f"You missed: {[l for l in secret_word if l not in tried_letters]}")

def easy_mode_hangman():
    """Even easier version with automatic hints"""
    
    words = ["cat", "dog", "sun", "moon", "hat", "cup", "pen", "key", "car", "bus"]
    secret_word = random.choice(words)
    
    guessed = ['_'] * len(secret_word)
    lives = 8  # More lives in easy mode
    tried = []
    
    print("😊 EASY MODE HANGMAN 😊")
    print("="*35)
    print(f"Word has {len(secret_word)} letters")
    print("Type 'hint' anytime for help!")
    print("="*35)
    
    turn = 0
    
    while '_' in guessed and lives > 0:
        turn += 1
        print(f"\n--- Turn {turn} ---")
        print(f"Lives: {lives} | Word: {' '.join(guessed)}")
        
        if tried:
            print(f"Tried: {', '.join(tried)}")
        
        # AUTOMATIC HINTS every 3 turns
        if turn % 3 == 0 and '_' in guessed:
            print("\n💡 AUTOMATIC HINT:")
            # Reveal a random missing letter
            missing = [i for i, l in enumerate(guessed) if l == '_']
            if missing:
                idx = random.choice(missing)
                guessed[idx] = secret_word[idx]
                print(f"   Letter '{secret_word[idx]}' revealed at position {idx + 1}")
                print(f"   New word: {' '.join(guessed)}")
        
        guess = input("\nYour letter (or 'hint'): ").lower()
        
        if guess == 'hint':
            print("\n💡 MANUAL HINT:")
            # Show which positions are still empty
            empty_positions = [str(i+1) for i, l in enumerate(guessed) if l == '_']
            print(f"   Still need letters at positions: {', '.join(empty_positions)}")
            
            # Give a clue about the word
            if len(secret_word) == 3:
                print("   It's a 3-letter common word")
            elif 'a' in secret_word:
                print("   The word contains the letter 'a'")
            continue
        
        if len(guess) != 1:
            print("Enter one letter please!")
            continue
        
        if guess in tried:
            print("Already tried that!")
            continue
        
        tried.append(guess)
        
        if guess in secret_word:
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    guessed[i] = guess
            print(f"Good! '{guess}' is in the word")
        else:
            lives -= 1
            print(f"No '{guess}' in the word")
            if lives <= 2:
                print("💡 Tip: Try vowels like a, e, i, o, u")
    
    print("\n" + "="*35)
    if '_' not in guessed:
        print(f"🎉 YOU WON! Word: {secret_word}")
    else:
        print(f"Try again! Word was: {secret_word}")

def main():
    """Main menu to choose game mode"""
    
    print("🎮 HANGMAN GAME WITH HINTS 🎮")
    print("="*50)
    
    while True:
        print("\nChoose game mode:")
        print("1. Standard Mode (with hint/show commands)")
        print("2. Easy Mode (automatic hints)")
        print("3. Exit")
        
        choice = input("\nEnter choice (1-3): ").strip()
        
        if choice == '1':
            hangman_with_proper_hints()
        elif choice == '2':
            easy_mode_hangman()
        elif choice == '3':
            print("\nThanks for playing! Goodbye! 👋")
            break
        else:
            print("Please enter 1, 2, or 3")
        
        # Ask to play again
        play_more = input("\nPlay another game? (yes/no): ").lower()
        if play_more not in ['yes', 'y']:
            print("\nThanks for playing! 👋")
            break

if __name__ == "__main__":
    main()