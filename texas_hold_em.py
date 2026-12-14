# Python Poker
# Texas Hold'Em, YEEHAW!!!

import random
from itertools import combinations


suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']

ranks = [
    '2', '3', '4', '5', '6', '7',
    '8', '9', '10', 'J', 'Q', 'K', 'A'
]

card_symbols = {
    'Hearts': '♥',
    'Diamonds': '♦',
    'Clubs': '♣',
    'Spades': '♠'
}

rank_values = {
    '2': 2,
    '3': 3,
    '4': 4,
    '5': 5,
    '6': 6,
    '7': 7,
    '8': 8,
    '9': 9,
    '10': 10,
    'J': 11,
    'Q': 12,
    'K': 13,
    'A': 14
}


# Prints the welcome screen
def print_welcome():

    # Cowboy hat
    cowboy_hat = [
        '                        oooo     oooo',
        '                      o$$"""$oo$$"""""$o',
        '                     $"      $$"      $$$$',
        '                    $"      ""        $$$$$o',
        '                    $                  $$$$$o',
        '                   $                    $$$$$$',
        '                  $"                    "$$$$$',
        '                  $                      $$$$$$',
        '                 $"                      $$$$$$',
        '                 $                        $$$$$',
        '                 $                       o$$$$$',
        '                 $                       $$$$$$',
        '                 $                      o$$$$$$',
        '              ooo                      o$$$$$$$',
        '      ooo$$$$"" $                   oo$$$$$""""""oooo',
        '   oo"$$$$$$$ oo"" oooooooooooooooo$$"""           o$$"oo',
        '  o"  $$$$$$$ "$o           oo$$$$$"               $$$$o"$o',
        ' $    $$$$$$$  " ""oooooooooo$$$$"         o$      $$$$$$o"$',
        'o     $$""               oo$$$"           o$$     o$$$$$$$o$',
        '"o    $$             oo$$$$""            o$$$   o$$$$$$$$$$$',
        ' "$o  $$$oo                           $$$$$$$   ooo$$$$$""',
        '   "$$oooo ""            ooo$$$$      $$$$$$$$$$$$$$""',
        '       """"$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$""""""',
        '                 """"""""""""""""""'
    ]

    # Pistol
    pistol = [
        "  ######",
        "  ##    ##",
        "%%####%%####++++..",
        "%%..............",
        "##%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%##",
        "##..................................  ..##++++++++........##%%      ++++++++",
        "##                                      ##        ..      ##..%%      %%",
        "##                                      ##                ##..####    %%",
        "##########################################..........      ##......##",
        "..##++++++++++++++++++++++++++....##++++##..........      ##......##",
        "  ##..............................##....##                ##..####",
        "  ##%%%%%%%%%%%%%%%%%%%%%%%%%%%%%%##....##                ##..##..          ##++..",
        "                                  ##....##..........      ##%%..          ##++%%%%++",
        "                                  ##....  ##%%%%%%##%%%%####..        ..##++++++++++%%",
        "                                    ##....##    ..........        ..  ##++++++++++++++++",
        "                                    ########    ##############..    ##++++++++++++++++##",
        "                                          ##..##  ..##%%++##  ##    ##++++++++++++++++++##",
        "                                          ##..##      ##++##  ##    ####++++++++++++++++##",
        "                                          ##..##      ##++##  ##    ##  ##++++++++++++++++##",
        "                                          ##..##      ####..  ##  ++..    ##++++++++++++++##",
        "                                            ##  ##          ##..##        ##++++++++++++++++##",
        "                                              ##++##########  ##            ##++++++++++++++##",
        "                                                %%          ##              ##++++++++++++++##",
        "                                                ..%%%%%%%%%%..              ##++++++++++++++++%%",
        "                                                ..%%%%%%%%##                ##++++++++++++++++##",
        "                                                                            ##++++++++++++++++##",
        "                                                                            ##++++++++++++++++##",
        "                                                                            ##++++++++++++++++##",
        "                                                                            ##++++++++++++++++##",
        "                                                                            ##++++++++++++++++++##",
        "                                                                            ##++++++++++++++++++##",
        "                                                                          ##%%++++++++++++++++++##",
        "                                                                          ##%%##%%%%%%%%%%%%%%####",
        "                                                                          ........................"
    ]

    # Poker hand
    poker_hand = [
        "############################################################",
        "############################################################",
        "############################################################",
        "############################################################",
        "#################'##########################################",
        "############''     '###''''''''#############################",
        "#######''            ##           ##########################",
        "####'                '#           ##########################",
        "####                  ##          ###   '''#################",
        "####,       ##,,      '##         ##'        '##############",
        "#####      ########,,  ##,        ##          ##############",
        "######    ############  ##,       ##         ##''###########",
        "######,  #############   ##       ##        ##'    '########",
        "#######  #########'''    '##      ##       ,##       '######",
        "########  '###' '#,       ##,     ##       ##          '####",
        "########,        #'        ##,    ##      ##'           ####",
        "#########                  '##   ,##     ,##          ,#####",
        "##########                ,##'   ###     ##         ,#######",
        "###########        ,,,,####''    ##'    ##'        #########",
        "###########,, ,,,#################'    ,##       ,##########",
        "###############################'       ##      ,############",
        "#################################,,,,,##'     ##############",
        "##################################'###'     ,###############",
        "###################################,      ,#################",
        "#####################################,  ,###################",
        "############################################################",
        "############################################################",
        "############################################################",
        "############################################################",
        "############################################################"
    ]

    # Texas Hold'Em sign
    poker_sign = [
        "+--------------------------------+",
        "|                                |",
        "|         TEXAS HOLD 'EM         |",
        "|                                |",
        "|            ♠ ♥ ♣ ♦             |",
        "|                                |",
        "|          PYTHON POKER          |",
        "|                                |",
        "+--------------------------------+"
    ]

    pistol_width = max(len(line) for line in pistol)
    sign_width = max(len(line) for line in poker_sign)
    hand_width = max(len(line) for line in poker_hand)

    gap = 5
    banner_start = 0

    sign_start = (
        banner_start
        + pistol_width
        + gap
    )

    sign_center = (
        sign_start
        + sign_width // 2
    )

    hat_width = max(
        len(line)
        for line in cowboy_hat
    )

    hat_start = (
        sign_center
        - hat_width // 2
    )

    for line in cowboy_hat:
        print(
            " " * hat_start
            + line
        )

    print()

    yeehaw = "YEEHAW!!!"

    yeehaw_start = (
        sign_center
        - len(yeehaw) // 2
    )

    print(
        " " * yeehaw_start
        + yeehaw
    )

    banner_height = max(
        len(pistol),
        len(poker_hand)
    )

    sign_top = (
        banner_height
        - len(poker_sign)
    ) // 2

    hand_top = (
        banner_height
        - len(poker_hand)
    ) // 2

    for row_number in range(
        banner_height
    ):

        if row_number < len(pistol):
            pistol_row = pistol[
                row_number
            ]
        else:
            pistol_row = ""

        if (
            row_number >= sign_top
            and row_number
            < sign_top + len(poker_sign)
        ):
            sign_row = poker_sign[
                row_number - sign_top
            ]
        else:
            sign_row = ""

        if (
            row_number >= hand_top
            and row_number
            < hand_top + len(poker_hand)
        ):
            hand_row = poker_hand[
                row_number - hand_top
            ]
        else:
            hand_row = ""

        pistol_section = (
            pistol_row.ljust(
                pistol_width
            )
        )

        sign_section = (
            sign_row.ljust(
                sign_width
            )
        )

        hand_section = (
            hand_row.ljust(
                hand_width
            )
        )

        banner_row = (
            " " * banner_start
            + pistol_section
            + " " * gap
            + sign_section
            + " " * gap
            + hand_section
        )

        print(
            banner_row.rstrip()
        )

    welcome = (
        "Howdy! Welcome to the table, partner!"
    )

    welcome_start = (
        sign_center
        - len(welcome) // 2
    )

    print(
        " " * welcome_start
        + welcome
    )

    print()


# Prints a giant Texas flag to hide
# the previous player's cards
def print_texas_flag():

    flag_width = 180
    flag_height = 54

    left_width = (
        flag_width // 3
    )

    right_width = (
        flag_width
        - left_width
    )

    half_height = (
        flag_height // 2
    )

    star = [
        "             ██             ",
        "            ████            ",
        "           ██████           ",
        "          ████████          ",
        "         ██████████         ",
        "████████████████████████████",
        " ██████████████████████████ ",
        "   ██████████████████████   ",
        "     ██████████████████     ",
        "       ██████████████       ",
        "        ████████████        ",
        "        ████████████        ",
        "       ██████████████       ",
        "      ██████    ██████      ",
        "     █████        █████     ",
        "    ████            ████    ",
        "   ███                ███   "
    ]

    star_height = len(star)

    star_width = max(
        len(line)
        for line in star
    )

    star_top = (
        flag_height
        - star_height
    ) // 2

    star_left = (
        left_width
        - star_width
    ) // 2

    print()

    print(
        "╭"
        + "─" * flag_width
        + "╮"
    )

    for row in range(
        flag_height
    ):

        left_row = (
            " " * left_width
        )

        if (
            row >= star_top
            and row
            < star_top + star_height
        ):

            star_row = star[
                row - star_top
            ]

            left_row = (
                " " * star_left
                + star_row
                + " " * (
                    left_width
                    - star_left
                    - len(star_row)
                )
            )

        if row < half_height:

            right_row = (
                "░" * right_width
            )

        else:

            right_row = (
                "▓" * right_width
            )

        print(
            "│"
            + left_row
            + right_row
            + "│"
        )

    print(
        "╰"
        + "─" * flag_width
        + "╯"
    )

    print()


# Prints the transition screen
# between players
def print_player_transition(
    next_player
):

    print_texas_flag()

    transition_width = 182

    print(
        "TEXAS HOLD 'EM".center(
            transition_width
        )
    )

    print()

    print(
        "PASS TO THE NEXT PLAYER".center(
            transition_width
        )
    )

    print()

    print(
        next_player.upper().center(
            transition_width
        )
    )

    print()

    input(
        "Press Enter when you're ready..."
        .center(
            transition_width
        )
    )

    print()
    print()


# Creates a standard 52-card deck
def create_deck():

    return [
        {
            'rank': rank,
            'suit': suit
        }
        for suit in suits
        for rank in ranks
    ]


# Shuffles the deck
def shuffle_deck(deck):

    random.shuffle(deck)


# Deals cards to a player
def deal_hand(
    deck,
    num_cards=2
):

    return [
        deck.pop()
        for _ in range(num_cards)
    ]


# Deals community cards
def deal_community_cards(
    deck,
    num_cards
):

    return [
        deck.pop()
        for _ in range(num_cards)
    ]


# Creates the ASCII art for one card
def format_card(card):

    rank = card['rank']

    symbol = card_symbols[
        card['suit']
    ]

    if rank == 'J':

        return [
            "╭─────────────╮",
            "│J            │",
            f"│    {symbol} {symbol}      │",
            "│    .---.    │",
            "│   / o o \\   │",
            "│   | /_\\ |   │",
            "│    '---'    │",
            f"│      {symbol} {symbol}    │",
            "│            J│",
            "╰─────────────╯"
        ]

    if rank == 'Q':

        return [
            "╭─────────────╮",
            "│Q            │",
            f"│    {symbol} {symbol}      │",
            "│    .---.    │",
            "│   / ^ ^ \\   │",
            "│   | \\_/ |   │",
            "│    '---'    │",
            f"│      {symbol} {symbol}    │",
            "│            Q│",
            "╰─────────────╯"
        ]

    if rank == 'K':

        return [
            "╭─────────────╮",
            "│K            │",
            f"│    {symbol} {symbol}      │",
            "│    .---.    │",
            "│   / ^ ^ \\   │",
            "│   | /W\\ |   │",
            "│    '---'    │",
            f"│      {symbol} {symbol}    │",
            "│            K│",
            "╰─────────────╯"
        ]

    if rank == 'A':

        return [
            "╭─────────────╮",
            "│A            │",
            "│             │",
            "│             │",
            f"│      {symbol}      │",
            "│             │",
            "│             │",
            "│             │",
            "│            A│",
            "╰─────────────╯"
        ]

    pip_layouts = {

        '2': [
            f"│      {symbol}      │",
            "│             │",
            "│             │",
            "│             │",
            "│             │",
            f"│      {symbol}      │"
        ],

        '3': [
            f"│      {symbol}      │",
            "│             │",
            f"│      {symbol}      │",
            "│             │",
            "│             │",
            f"│      {symbol}      │"
        ],

        '4': [
            f"│   {symbol}     {symbol}   │",
            "│             │",
            "│             │",
            "│             │",
            "│             │",
            f"│   {symbol}     {symbol}   │"
        ],

        '5': [
            f"│   {symbol}     {symbol}   │",
            "│             │",
            f"│      {symbol}      │",
            "│             │",
            "│             │",
            f"│   {symbol}     {symbol}   │"
        ],

        '6': [
            f"│   {symbol}     {symbol}   │",
            "│             │",
            f"│   {symbol}     {symbol}   │",
            "│             │",
            "│             │",
            f"│   {symbol}     {symbol}   │"
        ],

        '7': [
            f"│   {symbol}     {symbol}   │",
            f"│      {symbol}      │",
            f"│   {symbol}     {symbol}   │",
            "│             │",
            "│             │",
            f"│   {symbol}     {symbol}   │"
        ],

        '8': [
            f"│   {symbol}     {symbol}   │",
            f"│      {symbol}      │",
            f"│   {symbol}     {symbol}   │",
            f"│      {symbol}      │",
            "│             │",
            f"│   {symbol}     {symbol}   │"
        ],

        '9': [
            f"│   {symbol}     {symbol}   │",
            f"│   {symbol}     {symbol}   │",
            f"│      {symbol}      │",
            f"│   {symbol}     {symbol}   │",
            "│             │",
            f"│   {symbol}     {symbol}   │"
        ],

        '10': [
            f"│   {symbol}     {symbol}   │",
            f"│   {symbol}     {symbol}   │",
            f"│      {symbol}      │",
            f"│   {symbol}     {symbol}   │",
            f"│   {symbol}     {symbol}   │",
            f"│      {symbol}      │"
        ]
    }

    return [
        "╭─────────────╮",
        f"│{rank:<13}│",
        *pip_layouts[rank],
        f"│{rank:>13}│",
        "╰─────────────╯"
    ]


# Prints multiple cards side by side
def print_cards(cards):

    formatted_cards = [
        format_card(card)
        for card in cards
    ]

    for line in range(
        len(formatted_cards[0])
    ):

        for card in formatted_cards:

            print(
                card[line],
                end="  "
            )

        print()


# Creates a card used only
# for the hand-ranking examples
def make_example_card(
    rank,
    suit
):

    return {
        'rank': rank,
        'suit': suit
    }


# Converts a group of cards into
# lines for side-by-side printing
def get_card_lines(cards):

    formatted_cards = [
        format_card(card)
        for card in cards
    ]

    card_lines = []

    for line_number in range(
        len(formatted_cards[0])
    ):

        line = ""

        for card in formatted_cards:

            line += (
                card[line_number]
                + "  "
            )

        card_lines.append(
            line.rstrip()
        )

    return card_lines


# Finds the width beneath the cards
# that make up the actual poker hand
def get_actual_hand_width(
    actual_hand_cards
):

    card_width = 15
    card_gap = 2

    return (
        actual_hand_cards
        * card_width
        + (
            actual_hand_cards - 1
        )
        * card_gap
    )


# Creates the underline and label
# used beneath an actual hand
def get_actual_hand_lines(
    actual_hand_cards
):

    underline_width = (
        get_actual_hand_width(
            actual_hand_cards
        )
    )

    underline = (
        "─" * underline_width
    )

    label = (
        "ACTUAL HAND".center(
            underline_width
        )
    )

    return (
        underline,
        label
    )


# Prints the poker hand rankings
# in two side-by-side columns
def print_hand_rankings():

    screen_width = 182
    column_width = 83
    column_gap = 6

    # Each ranking stores:
    # name, cards, and number of cards
    # making up the actual hand
    ranking_hands = [

        (
            "1. ROYAL FLUSH",
            [
                make_example_card(
                    'A',
                    'Spades'
                ),
                make_example_card(
                    'K',
                    'Spades'
                ),
                make_example_card(
                    'Q',
                    'Spades'
                ),
                make_example_card(
                    'J',
                    'Spades'
                ),
                make_example_card(
                    '10',
                    'Spades'
                )
            ],
            5
        ),

        (
            "2. STRAIGHT FLUSH",
            [
                make_example_card(
                    '9',
                    'Hearts'
                ),
                make_example_card(
                    '8',
                    'Hearts'
                ),
                make_example_card(
                    '7',
                    'Hearts'
                ),
                make_example_card(
                    '6',
                    'Hearts'
                ),
                make_example_card(
                    '5',
                    'Hearts'
                )
            ],
            5
        ),

        (
            "3. FOUR OF A KIND",
            [
                make_example_card(
                    'K',
                    'Spades'
                ),
                make_example_card(
                    'K',
                    'Hearts'
                ),
                make_example_card(
                    'K',
                    'Diamonds'
                ),
                make_example_card(
                    'K',
                    'Clubs'
                ),
                make_example_card(
                    '3',
                    'Spades'
                )
            ],
            4
        ),

        (
            "4. FULL HOUSE",
            [
                make_example_card(
                    'Q',
                    'Spades'
                ),
                make_example_card(
                    'Q',
                    'Hearts'
                ),
                make_example_card(
                    'Q',
                    'Diamonds'
                ),
                make_example_card(
                    '7',
                    'Clubs'
                ),
                make_example_card(
                    '7',
                    'Spades'
                )
            ],
            5
        ),

        (
            "5. FLUSH",
            [
                make_example_card(
                    'A',
                    'Clubs'
                ),
                make_example_card(
                    'J',
                    'Clubs'
                ),
                make_example_card(
                    '8',
                    'Clubs'
                ),
                make_example_card(
                    '5',
                    'Clubs'
                ),
                make_example_card(
                    '2',
                    'Clubs'
                )
            ],
            5
        ),

        (
            "6. STRAIGHT",
            [
                make_example_card(
                    '10',
                    'Spades'
                ),
                make_example_card(
                    '9',
                    'Hearts'
                ),
                make_example_card(
                    '8',
                    'Diamonds'
                ),
                make_example_card(
                    '7',
                    'Clubs'
                ),
                make_example_card(
                    '6',
                    'Spades'
                )
            ],
            5
        ),

        (
            "7. THREE OF A KIND",
            [
                make_example_card(
                    '8',
                    'Spades'
                ),
                make_example_card(
                    '8',
                    'Hearts'
                ),
                make_example_card(
                    '8',
                    'Diamonds'
                ),
                make_example_card(
                    'K',
                    'Clubs'
                ),
                make_example_card(
                    '3',
                    'Spades'
                )
            ],
            3
        ),

        (
            "8. TWO PAIR",
            [
                make_example_card(
                    'A',
                    'Spades'
                ),
                make_example_card(
                    'A',
                    'Hearts'
                ),
                make_example_card(
                    '6',
                    'Diamonds'
                ),
                make_example_card(
                    '6',
                    'Clubs'
                ),
                make_example_card(
                    '2',
                    'Spades'
                )
            ],
            4
        ),

        (
            "9. ONE PAIR",
            [
                make_example_card(
                    'J',
                    'Spades'
                ),
                make_example_card(
                    'J',
                    'Hearts'
                ),
                make_example_card(
                    'A',
                    'Diamonds'
                ),
                make_example_card(
                    '8',
                    'Clubs'
                ),
                make_example_card(
                    '4',
                    'Spades'
                )
            ],
            2
        ),

        (
            "10. HIGH CARD",
            [
                make_example_card(
                    'A',
                    'Clubs'
                ),
                make_example_card(
                    'K',
                    'Spades'
                ),
                make_example_card(
                    '8',
                    'Clubs'
                ),
                make_example_card(
                    '7',
                    'Clubs'
                ),
                make_example_card(
                    '4',
                    'Diamonds'
                )
            ],
            1
        )
    ]

    print()
    print(
        "=" * screen_width
    )

    print(
        "POKER HAND RANKINGS".center(
            screen_width
        )
    )

    print(
        "=" * screen_width
    )

    print()
    print()

    # Rankings 1-5 go down the left.
    # Rankings 6-10 go down the right.
    for row in range(5):

        left_name = (
            ranking_hands[
                row
            ][0]
        )

        left_cards = (
            ranking_hands[
                row
            ][1]
        )

        left_actual_cards = (
            ranking_hands[
                row
            ][2]
        )

        right_name = (
            ranking_hands[
                row + 5
            ][0]
        )

        right_cards = (
            ranking_hands[
                row + 5
            ][1]
        )

        right_actual_cards = (
            ranking_hands[
                row + 5
            ][2]
        )

        print(
            left_name.ljust(
                column_width
            )
            + " " * column_gap
            + right_name
        )

        print()

        left_lines = get_card_lines(
            left_cards
        )

        right_lines = get_card_lines(
            right_cards
        )

        for line_number in range(
            len(left_lines)
        ):

            print(
                left_lines[
                    line_number
                ].ljust(
                    column_width
                )
                + " " * column_gap
                + right_lines[
                    line_number
                ]
            )

        left_underline, left_label = (
            get_actual_hand_lines(
                left_actual_cards
            )
        )

        right_underline, right_label = (
            get_actual_hand_lines(
                right_actual_cards
            )
        )

        print(
            left_underline.ljust(
                column_width
            )
            + " " * column_gap
            + right_underline
        )

        print(
            left_label.ljust(
                column_width
            )
            + " " * column_gap
            + right_label
        )

        print()
        print()

    print(
        "=" * screen_width
    )

    print()

    ready_message = (
        "Press Enter when everyone "
        "is ready to play..."
    )

    input(
        ready_message.center(
            screen_width
        )
    )

    print()
    print()


# Prints the best five cards and
# underlines the actual made hand
def print_best_cards(
    cards,
    score
):

    print_cards(
        cards
    )

    hand_type = score[0]

    if hand_type == 0:

        actual_hand_cards = 1

    elif hand_type == 1:

        actual_hand_cards = 2

    elif hand_type == 2:

        actual_hand_cards = 4

    elif hand_type == 3:

        actual_hand_cards = 3

    elif hand_type == 7:

        actual_hand_cards = 4

    else:

        actual_hand_cards = 5

    underline, label = (
        get_actual_hand_lines(
            actual_hand_cards
        )
    )

    print(
        underline
    )

    print(
        label
    )


# Allows one player to privately
# view their hand
def print_hand(
    player,
    hand
):

    input(
        f"{player}, press Enter "
        "to see your hand..."
    )

    print(
        f"\n{player}'s Hand:\n"
    )

    print_cards(
        hand
    )

    input(
        "\nPress Enter when you are finished "
        "viewing your cards..."
    )


# Prints community cards
def print_community_cards(
    community_cards,
    stage
):

    print(
        "\n=============================================="
    )

    print(
        f"{stage:^46}"
    )

    print(
        "==============================================\n"
    )

    print_cards(
        community_cards
    )

    print()


# Gets the number of players
def get_num_players():

    valid_number = False

    while not valid_number:

        try:

            num_players = int(
                input(
                    "How many players? (2-10): "
                )
            )

            if (
                num_players >= 2
                and num_players <= 10
            ):

                valid_number = True

            else:

                print(
                    "Please enter a number "
                    "from 2 to 10."
                )

        except ValueError:

            print(
                "Please enter a whole number "
                "from 2 to 10."
            )

    return num_players


# Evaluates exactly five cards
def evaluate_five_cards(cards):

    values = sorted(
        [
            rank_values[
                card['rank']
            ]
            for card in cards
        ],
        reverse=True
    )

    suits_in_hand = [
        card['suit']
        for card in cards
    ]

    value_counts = {}

    for value in values:

        if value not in value_counts:
            value_counts[value] = 0

        value_counts[value] += 1

    is_flush = (
        len(set(suits_in_hand))
        == 1
    )

    unique_values = sorted(
        set(values),
        reverse=True
    )

    straight_high = 0

    if len(unique_values) == 5:

        if (
            unique_values[0]
            - unique_values[4]
            == 4
        ):

            straight_high = (
                unique_values[0]
            )

        elif unique_values == [
            14,
            5,
            4,
            3,
            2
        ]:

            straight_high = 5

    groups = sorted(
        [
            (
                count,
                value
            )
            for value, count
            in value_counts.items()
        ],
        reverse=True
    )

    if (
        is_flush
        and straight_high > 0
    ):

        return (
            8,
            straight_high
        )

    if groups[0][0] == 4:

        four_value = (
            groups[0][1]
        )

        kicker = max(
            value
            for value in values
            if value != four_value
        )

        return (
            7,
            four_value,
            kicker
        )

    if (
        groups[0][0] == 3
        and groups[1][0] == 2
    ):

        return (
            6,
            groups[0][1],
            groups[1][1]
        )

    if is_flush:

        return (
            5,
            *values
        )

    if straight_high > 0:

        return (
            4,
            straight_high
        )

    if groups[0][0] == 3:

        three_value = (
            groups[0][1]
        )

        kickers = sorted(
            [
                value
                for value in values
                if value != three_value
            ],
            reverse=True
        )

        return (
            3,
            three_value,
            *kickers
        )

    pair_values = sorted(
        [
            value
            for value, count
            in value_counts.items()
            if count == 2
        ],
        reverse=True
    )

    if len(pair_values) == 2:

        kicker = max(
            value
            for value in values
            if value not in pair_values
        )

        return (
            2,
            pair_values[0],
            pair_values[1],
            kicker
        )

    if len(pair_values) == 1:

        pair_value = (
            pair_values[0]
        )

        kickers = sorted(
            [
                value
                for value in values
                if value != pair_value
            ],
            reverse=True
        )

        return (
            1,
            pair_value,
            *kickers
        )

    return (
        0,
        *values
    )


# Finds the best possible five-card hand
def evaluate_hand(
    hand,
    community_cards
):

    all_cards = (
        hand
        + community_cards
    )

    best_score = None
    best_cards = None

    for five_cards in combinations(
        all_cards,
        5
    ):

        score = evaluate_five_cards(
            five_cards
        )

        if (
            best_score is None
            or score > best_score
        ):

            best_score = score

            best_cards = list(
                five_cards
            )

    return (
        best_score,
        best_cards
    )


# Converts a card value into
# a readable rank
def get_rank_name(value):

    rank_names = {
        14: "A",
        13: "K",
        12: "Q",
        11: "J",
        10: "10",
        9: "9",
        8: "8",
        7: "7",
        6: "6",
        5: "5",
        4: "4",
        3: "3",
        2: "2"
    }

    return rank_names[value]


# Converts a rank into a
# plural readable name
def get_plural_rank_name(value):

    rank_names = {
        14: "Aces",
        13: "Kings",
        12: "Queens",
        11: "Jacks",
        10: "10s",
        9: "9s",
        8: "8s",
        7: "7s",
        6: "6s",
        5: "5s",
        4: "4s",
        3: "3s",
        2: "2s"
    }

    return rank_names[value]


# Returns the poker hand name
def get_hand_name(score):

    if (
        score[0] == 8
        and score[1] == 14
    ):

        return "Royal Flush"

    hand_names = {
        8: "Straight Flush",
        7: "Four of a Kind",
        6: "Full House",
        5: "Flush",
        4: "Straight",
        3: "Three of a Kind",
        2: "Two Pair",
        1: "One Pair",
        0: "High Card"
    }

    return hand_names[
        score[0]
    ]


# Returns a detailed description
# of the poker hand
def get_hand_description(score):

    hand_type = score[0]

    if (
        hand_type == 8
        and score[1] == 14
    ):

        return "Royal Flush"

    if hand_type == 8:

        return (
            "Straight Flush - "
            + get_rank_name(
                score[1]
            )
            + " High"
        )

    if hand_type == 7:

        return (
            "Four of a Kind - "
            + get_plural_rank_name(
                score[1]
            )
        )

    if hand_type == 6:

        return (
            "Full House - "
            + get_plural_rank_name(
                score[1]
            )
            + " over "
            + get_plural_rank_name(
                score[2]
            )
        )

    if hand_type == 5:

        return (
            "Flush - "
            + get_rank_name(
                score[1]
            )
            + " High"
        )

    if hand_type == 4:

        return (
            "Straight - "
            + get_rank_name(
                score[1]
            )
            + " High"
        )

    if hand_type == 3:

        return (
            "Three of a Kind - "
            + get_plural_rank_name(
                score[1]
            )
        )

    if hand_type == 2:

        return (
            "Two Pair - "
            + get_plural_rank_name(
                score[1]
            )
            + " and "
            + get_plural_rank_name(
                score[2]
            )
        )

    if hand_type == 1:

        return (
            "One Pair - "
            + get_plural_rank_name(
                score[1]
            )
        )

    return (
        "High Card - "
        + get_rank_name(
            score[1]
        )
    )


# Returns kicker information
def get_kicker_description(score):

    hand_type = score[0]

    if hand_type == 7:

        return (
            "Kicker: "
            + get_rank_name(
                score[2]
            )
        )

    if hand_type == 3:

        kickers = [
            get_rank_name(value)
            for value in score[2:]
        ]

        return (
            "Kickers: "
            + ", ".join(kickers)
        )

    if hand_type == 2:

        return (
            "Kicker: "
            + get_rank_name(
                score[3]
            )
        )

    if hand_type == 1:

        kickers = [
            get_rank_name(value)
            for value in score[2:]
        ]

        return (
            "Kickers: "
            + ", ".join(kickers)
        )

    if hand_type == 0:

        kickers = [
            get_rank_name(value)
            for value in score[2:]
        ]

        return (
            "Kickers: "
            + ", ".join(kickers)
        )

    if hand_type == 5:

        remaining_cards = [
            get_rank_name(value)
            for value in score[2:]
        ]

        return (
            "Remaining Cards: "
            + ", ".join(
                remaining_cards
            )
        )

    return ""


# Sorts the best five cards
# into an easier order to read
def sort_best_cards(
    cards,
    score
):

    hand_type = score[0]
    card_groups = {}

    for card in cards:

        value = rank_values[
            card['rank']
        ]

        if value not in card_groups:
            card_groups[value] = []

        card_groups[value].append(
            card
        )

    sorted_cards = []

    if hand_type == 7:

        sorted_cards.extend(
            card_groups[
                score[1]
            ]
        )

        sorted_cards.extend(
            card_groups[
                score[2]
            ]
        )

    elif hand_type == 6:

        sorted_cards.extend(
            card_groups[
                score[1]
            ]
        )

        sorted_cards.extend(
            card_groups[
                score[2]
            ]
        )

    elif hand_type == 3:

        sorted_cards.extend(
            card_groups[
                score[1]
            ]
        )

        for value in score[2:]:

            sorted_cards.extend(
                card_groups[value]
            )

    elif hand_type == 2:

        sorted_cards.extend(
            card_groups[
                score[1]
            ]
        )

        sorted_cards.extend(
            card_groups[
                score[2]
            ]
        )

        sorted_cards.extend(
            card_groups[
                score[3]
            ]
        )

    elif hand_type == 1:

        sorted_cards.extend(
            card_groups[
                score[1]
            ]
        )

        for value in score[2:]:

            sorted_cards.extend(
                card_groups[value]
            )

    elif (
        hand_type == 4
        or hand_type == 8
    ):

        if score[1] == 5:

            straight_order = [
                5,
                4,
                3,
                2,
                14
            ]

        else:

            straight_order = [
                score[1],
                score[1] - 1,
                score[1] - 2,
                score[1] - 3,
                score[1] - 4
            ]

        for value in straight_order:

            sorted_cards.extend(
                card_groups[value]
            )

    else:

        values = sorted(
            card_groups.keys(),
            reverse=True
        )

        for value in values:

            sorted_cards.extend(
                card_groups[value]
            )

    return sorted_cards


# Determines the winner
def determine_winner(
    hands,
    community_cards
):

    player_results = {}
    best_score = None

    for player, hand in hands.items():

        score, best_cards = evaluate_hand(
            hand,
            community_cards
        )

        player_results[
            player
        ] = {
            'score': score,
            'best_cards': best_cards
        }

        if (
            best_score is None
            or score > best_score
        ):

            best_score = score

    winners = []

    for player in hands:

        if (
            player_results[
                player
            ]['score']
            == best_score
        ):

            winners.append(
                player
            )

    return (
        winners,
        player_results
    )


# Explains a High Card win
def print_high_card_win_reason(
    winner,
    players,
    player_results
):

    winner_score = player_results[
        winner
    ]['score']

    if winner_score[0] != 0:
        return

    print()
    print(
        f"Why {winner} wins:"
    )

    best_loser = None
    best_loser_score = None

    for player in players:

        if player != winner:

            score = player_results[
                player
            ]['score']

            if (
                best_loser_score is None
                or score > best_loser_score
            ):

                best_loser = player
                best_loser_score = score

    if (
        best_loser_score is not None
        and best_loser_score[0] == 0
    ):

        winner_values = list(
            winner_score[1:]
        )

        loser_values = list(
            best_loser_score[1:]
        )

        difference_position = 0

        for index in range(5):

            if (
                winner_values[index]
                != loser_values[index]
            ):

                difference_position = index
                break

        if difference_position == 0:

            winner_difference = get_rank_name(
                winner_values[0]
            )

            loser_difference = get_rank_name(
                loser_values[0]
            )

            print(
                "High Card hands are compared "
                "by their highest card first."
            )

            print(
                f"{winner}'s "
                f"{winner_difference} beats "
                f"{best_loser}'s "
                f"{loser_difference}."
            )

        else:

            highest_card = get_rank_name(
                winner_values[0]
            )

            print(
                f"Both {winner} and "
                f"{best_loser} have "
                f"{highest_card} High."
            )

            print(
                "When High Card hands have "
                "the same highest card,"
            )

            print(
                "the remaining cards are "
                "compared from highest to lowest."
            )

            winner_difference = get_rank_name(
                winner_values[
                    difference_position
                ]
            )

            loser_difference = get_rank_name(
                loser_values[
                    difference_position
                ]
            )

            print(
                f"{winner}'s "
                f"{winner_difference} beats "
                f"{best_loser}'s "
                f"{loser_difference}."
            )

    print()


# Prints the victory screen
def print_victory_screen(
    winners,
    player_results
):

    cowboy = [
        "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⣾⣿⡦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠀⠀⣰⣿⣿⣿⣿⣷⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠈⠻⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠆⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⣿⣿⣿⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⣿⣿⣿⣦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⢀⣀⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣤⡀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⢀⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀",
        "⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⡀⠀",
        "⠀⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠉⠻⣿⣿⣿⣿⡆",
        "⠀⢀⣾⣿⣿⣿⠟⠁⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠸⣿⣿⣿⣷",
        "⠀⢸⣿⣿⣿⡏⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⣿⣿⣿⣿",
        "⠀⣿⣿⣿⣿⠀⢀⣄⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡏⢠⡄⠀⠀⢹⣿⣿⡟",
        "⠀⣿⣿⣿⠏⠀⢸⣇⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⢸⣷⡠⠶⣿⣿⣿⠋",
        "⠰⣿⣿⣿⠀⠈⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⢸⣿⡿⠀",
        "⢠⣿⣿⠿⣧⠀⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠃⢠⣿⠟⠁⠀",
        "⣿⣿⠃⠀⠈⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠂⠀⠁⠀⠀⠀",
        "⠘⠟⠃⠀⠀⠀⠀⢹⣿⣿⣿⣿⣿⣿⡟⠉⢿⣿⣿⣿⣿⣿⣿⠉⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣿⣿⣿⡟⠀⠀⠈⢿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⢠⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⢿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⠀⣸⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⢀⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠘⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⢠⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀",
        "⠀⠀⠀⠀⢸⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀",
        "⠀⠀⠀⣠⣾⣿⣿⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠿⠿⠿⣿⣿⣶⣦⠄⠀⠀"
    ]

    screen_width = 182

    cowboy_width = max(
        len(line)
        for line in cowboy
    )

    cowboy_start = (
        screen_width
        - cowboy_width
    ) // 2

    print()
    print()

    for line in cowboy:

        print(
            " " * cowboy_start
            + line
        )

    print()
    print()

    if len(winners) == 1:

        winner_text = (
            winners[0].upper()
        )

        hand_text = get_hand_name(
            player_results[
                winners[0]
            ]['score']
        ).upper()

        title_text = (
            "★ WINNER ★"
        )

    else:

        winner_text = (
            " & ".join(
                winner.upper()
                for winner in winners
            )
        )

        hand_text = get_hand_name(
            player_results[
                winners[0]
            ]['score']
        ).upper()

        title_text = (
            "★ SPLIT POT ★"
        )

    box_width = 28

    winner_box = [
        "╭" + "─" * box_width + "╮",
        "│" + " " * box_width + "│",
        # The star title displays one column wider in the terminal,
        # so use one less character of padding on this row
        "│" + title_text.center(box_width - 1) + "│",
        "│" + " " * box_width + "│",
        "│" + winner_text.center(box_width) + "│",
        "│" + " " * box_width + "│",
        "│" + hand_text.center(box_width) + "│",
        "│" + " " * box_width + "│",
        "╰" + "─" * box_width + "╯"
    ]

    total_box_width = (
        box_width + 2
    )

    box_start = (
        screen_width
        - total_box_width
    ) // 2

    for line in winner_box:

        print(
            " " * box_start
            + line
        )

    print()
    print()

    yeehaw = "YEEHAW!!!"

    yeehaw_start = (
        screen_width
        - len(yeehaw)
    ) // 2

    print(
        " " * yeehaw_start
        + yeehaw
    )

    print()
    print()


# Prints the showdown
def print_showdown(
    players,
    hands,
    community_cards
):

    print(
        "\n=============================================="
    )

    print(
        f"{'SHOWDOWN':^46}"
    )

    print(
        "==============================================\n"
    )

    winners, player_results = determine_winner(
        hands,
        community_cards
    )

    for player_number in range(
        len(players)
    ):

        player = players[
            player_number
        ]

        print(
            f"{player}:"
        )

        print_cards(
            hands[player]
        )

        score = player_results[
            player
        ]['score']

        best_cards = player_results[
            player
        ]['best_cards']

        hand_description = (
            get_hand_description(
                score
            )
        )

        kicker_description = (
            get_kicker_description(
                score
            )
        )

        best_cards = sort_best_cards(
            best_cards,
            score
        )

        print(
            f"Best Hand: "
            f"{hand_description}"
        )

        if kicker_description != "":

            print(
                kicker_description
            )

        print(
            "Best 5 Cards:"
        )

        print_best_cards(
            best_cards,
            score
        )

        # Adds three blank lines between
        # players during the showdown
        if (
            player_number
            < len(players) - 1
        ):

            print()
            print()
            print()

    print()
    print(
        "=============================================="
    )

    if len(winners) == 1:

        winner = winners[0]

        hand_description = (
            get_hand_description(
                player_results[
                    winner
                ]['score']
            )
        )

        print(
            f"\nYEEHAW! {winner} wins "
            f"with {hand_description}!"
        )

        print_high_card_win_reason(
            winner,
            players,
            player_results
        )

    else:

        hand_description = (
            get_hand_description(
                player_results[
                    winners[0]
                ]['score']
            )
        )

        print(
            "\nWE'VE GOT A SPLIT!"
        )

        print()

        print(
            ", ".join(
                winners
            )
        )

        print(
            f"tie with "
            f"{hand_description}!"
        )

    print(
        "\n=============================================="
    )

    print_victory_screen(
        winners,
        player_results
    )


# Runs the Texas Hold'Em game
def texas_holdem():

    print_welcome()

    num_players = get_num_players()

    # Shows the hand-ranking refresher
    # before anyone sees private cards
    print_hand_rankings()

    players = [
        f'Player {i + 1}'
        for i in range(num_players)
    ]

    deck = create_deck()

    shuffle_deck(
        deck
    )

    hands = {
        player: deal_hand(deck)
        for player in players
    }

    for player_number in range(
        len(players)
    ):

        player = players[
            player_number
        ]

        print_hand(
            player,
            hands[player]
        )

        if (
            player_number
            < len(players) - 1
        ):

            next_player = players[
                player_number + 1
            ]

            print_player_transition(
                next_player
            )

        else:

            # Extra spacing only after
            # the final player's cards
            print(
                "\n" * 6,
                end=""
            )

            print_texas_flag()

    community_cards = deal_community_cards(
        deck,
        5
    )

    input(
        "Press Enter to reveal the Flop..."
    )

    print_community_cards(
        community_cards[:3],
        "FLOP"
    )

    input(
        "Press Enter to reveal the Turn..."
    )

    print_community_cards(
        community_cards[:4],
        "TURN"
    )

    input(
        "Press Enter to reveal the River..."
    )

    print_community_cards(
        community_cards,
        "RIVER"
    )

    input(
        "Press Enter for the Showdown..."
    )

    print_showdown(
        players,
        hands,
        community_cards
    )


# Starts the game
texas_holdem()
