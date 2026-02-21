def main():
    print(play())

def play():
    import random
    user = input("'r' for rock, 'p' for paper, 's' for scissors: ")
    computer = random.choice(['r','p','s'])
    if user == computer:
        return "It's a tie"
    if is_win(user,computer):
         return 'You won!'
    return 'You lost!'

def is_win(player,opponent):
    if (player=='r' and opponent == 's') or (player=='s' and opponent=='p')\
        or (player == 'p' and opponent == 'r'):
            return True
    
if __name__ == "__main__":
    main()