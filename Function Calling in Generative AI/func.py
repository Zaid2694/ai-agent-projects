def check_seats(batch):
    seats={"Saturday":3, "Sunday":0}
    return seats.get(batch,"Batch has no found")
print(check_seats("Saturday"))