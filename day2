// Python: Learn List, dict and set comprehensions

students=[
    {"Name":"Jeevaa","track":"MCA","Marks":20},
    {"Name":"nilaaa","track":"MCA","Marks":45},
    {"Name":"Advik","track":"BCA","Marks":81},
    {"Name":"Aadhu","track":"MCA","Marks":96}
]

ranked=sorted(students , key=lambda s:s["Marks"],reverse=True)
print(ranked)

honor_roll=[s["Name"] for s in students if s["Marks"]>=80]
print(honor_roll)

score_lookup={s["Name"]: s["Marks"] for s in students}
print(score_lookup)

unique_tracks={s["track"] for s in students}
print(unique_tracks)
