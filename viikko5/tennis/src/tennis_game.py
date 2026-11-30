SCORE_NAMES = ["Love", "Fifteen", "Thirty", "Forty"]


class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == "player1":
            self.player1_points = self.player1_points + 1
        else:
            self.player2_points = self.player2_points + 1

    def get_score(self):
        if self.player1_points == self.player2_points and self.player1_points >= 3:
            return "Deuce"
        if self.player1_points >= 4 or self.player2_points >= 4:
            return endgame_score(self.player1_points, self.player2_points)
        return normal_score(self.player1_points, self.player2_points)


def normal_score(score1, score2):
    name1 = SCORE_NAMES[score1]
    name2 = "All" if score1 == score2 else SCORE_NAMES[score2]
    return f"{name1}-{name2}"


def endgame_score(score1, score2):
    leading_player = "player1" if score1 > score2 else "player2"
    lead = "Advantage" if abs(score1 - score2) == 1 else "Win for"
    return f"{lead} {leading_player}"
