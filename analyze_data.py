# analyze_data.py
def analyze_profile_data(data):
    user = data['data']['matchedUser']
    stats = user['submitStats']['acSubmissionNum']

    result = {
        "Username": user['username'],
        "Ranking": user['profile']['ranking'],
        "Reputation": user['profile']['reputation'],
        "Star Rating": user['profile']['starRating'],
        "Easy": stats[1]['count'],
        "Medium": stats[2]['count'],
        "Hard": stats[3]['count'],
        "Total Solved": stats[0]['count']
    }
    return result
