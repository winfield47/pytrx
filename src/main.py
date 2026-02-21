
import os

def main():
    
    userInput = input('You are alone in a forest: ')

    if userInput == 'shit':
        print('You take a shit. No one is around to hear it.')
        userInput = input('Will you eat it?: ')
        if userInput == 'yes':
            print('Ew.')
        if userInput == 'no':
            print('You starve and die.')

    if userInput == 'food':
        print('You look for food and can only find shit.')
        userInput = input('Will you eat it?: ')
        if userInput == 'yes':
            print('Ew.')
        if userInput == 'no':
            print('You starve and die.')

    if userInput != 'food' and userInput != 'shit':
        print('sorry i dont speak italian')


if __name__ == '__main__':
    _ = os.system('cls')
    main()
    print()
