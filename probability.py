import random
print("AI Expert System: Probability-Based Prediction")
weather = ["Sunny", "Rainy", "Cloudy", "moderate rain", "windy","cold"]
probabilities = [0.2,0.2,0.1,0.2,0.1,0.2]
while True:
    predict = input("\nDo you want to predict the weather? (yes/no): ").lower()
    if predict == "no":
        print("Exiting system...")
        break
    result = random.choices(weather, weights=probabilities, k=1)
    print("Predicted Weather:", result[0])
    