"""Synthetic learning demo: Customer Segmentation and Lifetime Value Consulting Analytics."""

def score(values):
    return round(sum(values)/len(values),3) if values else 0.0

def flag(value,threshold=0.7):
    return value < threshold

if __name__=="__main__":
    print({"score":score([0.8,0.9,0.7]),"needs_review":flag(0.6)})
