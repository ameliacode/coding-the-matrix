import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.vec import Vec, dot
from utils.vecutil import list2vec

# Task 3.12.1
strlist = list()
with open("03-vector/voting_record_dump109.txt", "r") as f:
    strlist = list(f)


def create_voting_dict(strlist: list):
    voting_dict = {}
    for line in strlist:
        parts = line.split()
        name = parts[0]
        votes = [int(vote) for vote in parts[3:]]
        voting_dict[name] = votes
    return voting_dict


voting_dict = create_voting_dict(strlist)


# Task 3.12.2
def policy_compare(sen_a: str, sen_b: str, voting_dict: dict) -> int:
    vec_a = list2vec(voting_dict[sen_a])
    vec_b = list2vec(voting_dict[sen_b])
    return dot(vec_a, vec_b)


# Task 3.12.3
def most_similar(sen: str, voting_dict: dict) -> str:
    max_similarity = -float("inf")
    most_similar_sen = None
    for other_sen in voting_dict:
        if other_sen != sen:
            similarity = policy_compare(sen, other_sen, voting_dict)
            if similarity > max_similarity:
                max_similarity = similarity
                most_similar_sen = other_sen
    return most_similar_sen


# Task 3.12.4
def least_similar(sen: str, voting_dict: dict) -> str:
    min_similarity = float("inf")
    least_similar_sen = None
    for other_sen in voting_dict:
        if other_sen != sen:
            similarity = policy_compare(sen, other_sen, voting_dict)
            if similarity < min_similarity:
                min_similarity = similarity
                least_similar_sen = other_sen
    return least_similar_sen


# Task 3.12.5
print(most_similar("Chafee", voting_dict))  # Jeffords
print(least_similar("Santorum", voting_dict))  # Feingold

# Task 3.12.6
print(policy_compare("Boxer", "Feinstein", voting_dict))


# Task 3.12.7
def find_average_similarity(sen: str, sen_set: set, voting_dict: dict) -> float:
    score_list = [
        policy_compare(sen, another_guy, voting_dict) for another_guy in sen_set
    ]
    if 0 < len(score_list):
        return sum(score_list) / len(score_list)
    else:
        return 0


senators = set()
democrats = set()
for line in strlist:
    parts = line.split()
    name = parts[0]
    party = parts[1]
    senators.add(name)
    democrats.add(name) if party == "D" else None

score_sen_map = {
    find_average_similarity(sen, democrats, voting_dict): sen for sen in senators
}

print(score_sen_map[max(score_sen_map.keys())])  # Biden


# Task 3.12.8
def find_average_record(sen_set: set, voting_dict: dict) -> Vec:
    num_votes = len(next(iter(voting_dict.values())))
    total_vec = list2vec([0] * num_votes)
    for sen in sen_set:
        sen_vec = list2vec(voting_dict[sen])
        total_vec += sen_vec
    average_vec = total_vec / len(sen_set)
    return average_vec


average_Democrates = find_average_record(democrats, voting_dict)
new_vd = create_voting_dict(strlist)
new_vd["avg"] = average_Democrates.f
print(most_similar("avg", new_vd))  # Biden


# Task 3.12.9
def bitter_rivals(voting_dict: dict) -> tuple:
    min_similarity = float("inf")
    rivals = (None, None)
    sen_list = list(voting_dict.keys())
    for i in range(len(sen_list)):
        for j in range(i + 1, len(sen_list)):
            sen_a = sen_list[i]
            sen_b = sen_list[j]
            similarity = policy_compare(sen_a, sen_b, voting_dict)
            if similarity < min_similarity:
                min_similarity = similarity
                rivals = (sen_a, sen_b)
    return rivals


print(bitter_rivals(voting_dict))  # ('Santorum', 'Feingold')
