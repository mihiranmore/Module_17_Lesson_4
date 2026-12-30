team1 = 120
team2 = 95
team3 = 140
team4 = 110
team5 = 85
 
total = team1 + team2 + team3 + team4 + team5
average = total / 5

print("Team 1 points : ",team1,"\n")
print("Team 2 points : ",team2,"\n")
print("Team 3 points : ",team3,"\n")
print("Team 4 points : ",team4,"\n")
print("Team 5 points : ",team5,"\n")

print("Total points :", total)
print("Average point :", average,"\n")
 
badge_per_point = 2
reward_badges = total * badge_per_point
print("Total reward bagdes are : ", reward_badges,"\n")
 
boxes = reward_badges // 25
leftover = reward_badges % 25
 
print("Boxes packed : ", boxes,"\n")
print("Leftover badges : ", leftover,"\n")
 
last_week = 450
 
print("Better than last week? :", total > last_week)
print("Same as last week?     :", total == last_week)
print("At least as good?      :", total >= last_week,"\n")
 
total += 30
print("After bonus points :", total,"\n")
 
total -= 15
print("After missed tasks :", total,"\n")
 
reward_stars = total * badge_per_point
boxes = reward_badges // 25
 
print("Final boxes packed :", boxes,"\n")