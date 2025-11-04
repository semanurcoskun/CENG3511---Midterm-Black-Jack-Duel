import pygame
import sys
import joblib
from blackkjack import Card, Deck, Player

try:
    ML_MODEL = joblib.load("blackjack_model.joblib")
    print("ML Model 'blackjack_model.joblib' loaded successfully.")
except FileNotFoundError:
    print("ERROR: 'blackjack_model.joblib' not found.")
    print("Please run 'train_ai.py' first to create the AI model.")
    sys.exit()


def get_ai_move(ai_player, human_player):
    ai_val = ai_player.hand_value

    if ai_val <= 16:
        return "hit"

    if human_player.is_standing and human_player.hand_value > ai_val:
        human_visible_card_val = human_player.hand[1].value

        if human_player.hand[1].rank == "A":
            human_visible_card_val = 11

        move_prediction = ML_MODEL.predict([[ai_val, human_visible_card_val]])
        return move_prediction[0]

    return "stand"


pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BLACKJACK DUEL")
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 32)
card_font = pygame.font.Font(None, 28)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (7, 94, 84)
RED = (200, 0, 0)
GRAY = (150, 150, 150)
LIGHT_GRAY = (200, 200, 200)


def draw_text(text, x, y, font_to_use=font, color=WHITE):
    text_surface = font_to_use.render(text, True, color)
    screen.blit(text_surface, (x, y))


def draw_card(card, x, y):
    card_rect = pygame.Rect(x, y, 75, 110)
    pygame.draw.rect(screen, WHITE, card_rect, border_radius=10)
    pygame.draw.rect(screen, BLACK, card_rect, 2, border_radius=10)
    rank_text = card_font.render(card.rank, True, BLACK)
    suit = card.suit[0].upper()
    color = RED if card.suit in ["hearts", "diamonds"] else BLACK
    suit_text = card_font.render(suit, True, color)
    screen.blit(rank_text, (x + 10, y + 10))
    screen.blit(suit_text, (x + 10, y + 35))


def draw_hand(player, y_pos, show_all=True):
    title = f"{player.name}'s Hand"
    if show_all or player.name == "You":
        title += f" (Value: {player.hand_value})"

    draw_text(title, 50, y_pos, small_font)

    for i, card in enumerate(player.hand):
        if not show_all and i == 0:
            card_rect = pygame.Rect(50 + i * 85, y_pos + 40, 75, 110)
            pygame.draw.rect(screen, RED, card_rect, border_radius=10)
            draw_text("?", card_rect.centerx - 8, card_rect.centery - 16, font, BLACK)
        else:
            draw_card(card, 50 + i * 85, y_pos + 40)


hit_button = pygame.Rect(WIDTH - 200, HEIGHT - 150, 150, 50)
stand_button = pygame.Rect(WIDTH - 200, HEIGHT - 80, 150, 50)


def draw_buttons(enabled=True):
    color = LIGHT_GRAY if enabled else GRAY
    pygame.draw.rect(screen, color, hit_button, border_radius=8)
    pygame.draw.rect(screen, color, stand_button, border_radius=8)
    draw_text("HIT", hit_button.x + 45, hit_button.y + 10, small_font, BLACK)
    draw_text("STAND", stand_button.x + 30, stand_button.y + 10, small_font, BLACK)


def main_game():
    deck = Deck()
    human_player = Player(name="You")
    ai_player = Player(name="AI Opponent")

    human_score = 0
    ai_score = 0

    current_turn = "human"
    message = "First to 3 points wins!"

    clock = pygame.time.Clock()
    while human_score < 3 and ai_score < 3:
        human_player.clear_hand()
        ai_player.clear_hand()
        deck = Deck()

        human_player.add_card(deck.deal_card())
        ai_player.add_card(deck.deal_card())
        human_player.add_card(deck.deal_card())
        ai_player.add_card(deck.deal_card())

        current_turn = "human"
        message = "Your turn! (First to 3 wins)"
        hand_running = True
        while hand_running:
            human_turn_active = (current_turn == "human") and (
                not human_player.is_busted
            )

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == pygame.MOUSEBUTTONDOWN and human_turn_active:
                    if hit_button.collidepoint(event.pos):
                        human_player.add_card(deck.deal_card())
                        message = "You Hit."
                        if human_player.is_busted:
                            message = "You Busted! AI wins the hand."
                            ai_score += 1
                            hand_running = False
                        current_turn = "ai"

                    elif stand_button.collidepoint(event.pos):
                        human_player.is_standing = True
                        message = "You Stand. AI's turn."
                        current_turn = "ai"

            if current_turn == "ai" and hand_running:
                screen.fill(GREEN)
                draw_text(
                    f"SCORE: You: {human_score} | AI: {ai_score}", 50, 20, small_font
                )
                draw_hand(ai_player, 80, show_all=False)
                draw_hand(human_player, 300, show_all=True)
                draw_buttons(enabled=False)
                draw_text(message, 50, HEIGHT - 70, small_font)
                pygame.display.flip()
                pygame.time.wait(1500)
                move = get_ai_move(ai_player, human_player)

                if move == "hit":
                    ai_player.add_card(deck.deal_card())
                    message = "AI hits..."
                    if ai_player.is_busted:
                        message = "AI Busted! You win the hand."
                        human_score += 1
                        if (
                            human_player.hand_value == 21
                            and len(human_player.hand) == 2
                        ):
                            human_score += 1
                        hand_running = False

                    current_turn = "human"
                    if human_player.is_standing:
                        current_turn = "ai"

                else:
                    ai_player.is_standing = True
                    message = "AI stands."

                    if human_player.is_standing:
                        hand_running = False
                    else:
                        current_turn = "human"

            screen.fill(GREEN)
            draw_text(f"SCORE: You: {human_score} | AI: {ai_score}", 50, 20, small_font)

            show_ai_hand = not hand_running
            draw_hand(ai_player, 80, show_all=show_ai_hand)
            draw_hand(human_player, 300, show_all=True)

            draw_buttons(enabled=human_turn_active)
            draw_text(message, 50, HEIGHT - 70, small_font)

            pygame.display.flip()
            clock.tick(30)

            if not hand_running:
                pygame.time.wait(2000)
                break

            if (human_player.is_standing and ai_player.is_standing) or not hand_running:
                hand_running = False
                pygame.time.wait(3000)
                break

        if (
            human_player.is_standing
            and ai_player.is_standing
            and not human_player.is_busted
            and not ai_player.is_busted
        ):
            if human_player.hand_value > ai_player.hand_value:
                message = "You win the hand!"
                human_score += 1
                if human_player.hand_value == 21 and len(human_player.hand) == 2:
                    human_score += 1
            elif ai_player.hand_value > human_player.hand_value:
                message = "AI wins the hand."
                ai_score += 1
            else:
                message = "It's a tie (Push)!"

            screen.fill(GREEN)
            draw_hand(ai_player, 80, show_all=True)
            draw_hand(human_player, 300, show_all=True)
            draw_text(message, 50, HEIGHT - 70, small_font, WHITE)
            draw_text(f"SCORE: You: {human_score} | AI: {ai_score}", 50, 20, small_font)
            pygame.display.flip()
            pygame.time.wait(4000)

    screen.fill(GREEN)
    final_message = (
        "Congratulations, You Won the Match!"
        if human_score >= 3
        else "Game Over, AI Won the Match."
    )
    draw_text(
        final_message, (WIDTH - font.size(final_message)[0]) // 2, HEIGHT // 2 - 50
    )
    draw_text(
        f"Final Score: You: {human_score} | AI: {ai_score}",
        (
            WIDTH
            - small_font.size(f"Final Score: You: {human_score} | AI: {ai_score}")[0]
        )
        // 2,
        HEIGHT // 2 + 20,
        small_font,
    )
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                pygame.quit()
                sys.exit()


if __name__ == "__main__":
    main_game()
