import csv
import sys

from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

TEST_SIZE = 0.4


def main():

    # Check command-line arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python shopping.py data")

    # Load data from spreadsheet and split into train and test sets
    evidence, labels = load_data(sys.argv[1])
    X_train, X_test, y_train, y_test = train_test_split(
        evidence, labels, test_size=TEST_SIZE
    )

    # Train model and make predictions
    model = train_model(X_train, y_train)
    predictions = model.predict(X_test)
    sensitivity, specificity = evaluate(y_test, predictions)

    # Print results
    print(f"Correct: {(y_test == predictions).sum()}")
    print(f"Incorrect: {(y_test != predictions).sum()}")
    print(f"True Positive Rate: {100 * sensitivity:.2f}%")
    print(f"True Negative Rate: {100 * specificity:.2f}%")


def load_data(filename):
    """
    Load shopping data from a CSV file `filename` and convert into a list of
    evidence lists and a list of labels. Return a tuple (evidence, labels).

    evidence should be a list of lists, where each list contains the
    following values, in order:
        - Administrative, an integer
        - Administrative_Duration, a floating point number
        - Informational, an integer
        - Informational_Duration, a floating point number
        - ProductRelated, an integer
        - ProductRelated_Duration, a floating point number
        - BounceRates, a floating point number
        - ExitRates, a floating point number
        - PageValues, a floating point number
        - SpecialDay, a floating point number
        - Month, an index from 0 (January) to 11 (December)
        - OperatingSystems, an integer
        - Browser, an integer
        - Region, an integer
        - TrafficType, an integer
        - VisitorType, an integer 0 (not returning) or 1 (returning)
        - Weekend, an integer 0 (if false) or 1 (if true)

    labels should be the corresponding list of labels, where each label
    is 1 if Revenue is true, and 0 otherwise.
    """
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    with open(filename) as csvfile:
        reader = csv.DictReader(csvfile)
        next(reader)
        evidence_list = []
        labels_list = []
        for row in reader:
            evidence_item = [
                int(row['Administrative']),  # Administrative, an integer
                float(row['Administrative_Duration']),  # Administrative_Duration, a floating point number
                int(row['Informational']),  # Informational, an integer
                float(row['Informational_Duration']),  # Informational_Duration, a floating point number
                int(row['ProductRelated']),  # ProductRelated, an integer
                float(row['ProductRelated_Duration']),  # ProductRelated_Duration, a floating point number
                float(row['BounceRates']),  # BounceRates, a floating point number
                float(row['ExitRates']), # ExitRates, a floating point number
                float(row['PageValues']),  # PageValues, a floating point number
                float(row['SpecialDay']),  # SpecialDay, a floating point number
                months.index(row['Month']),  # Month, an index from 0(January) to 11(December)
                int(row['OperatingSystems']),  # OperatingSystems, an integer
                int(row['Browser']),  # Browser, an integer
                int(row['Region']),  # Region, an integer
                int(row['TrafficType']),  # TrafficType, an integer
                0 if row['VisitorType'] == 'New_Visitor' else 1,  # VisitorType, an integer, 0(not returning) or 1(returning)
                1 if bool(row['Weekend']) else 0,  # Weekend, an integer 0 (if false) or 1 (if true)
            ]
            evidence_list.append(evidence_item)
            labels_list.append(1 if bool(row['Revenue']) else 0)  # 1 if Revenue is true, and 0 otherwise
    for item in evidence_list:
        if len(item) != 17:
            print(len(item), end=" ")
    return [evidence_list, labels_list]


def train_model(evidence, labels):
    """
    Given a list of evidence lists and a list of labels, return a
    fitted k-nearest neighbor model (k=1) trained on the data.
    """
    model = KNeighborsClassifier()
    model.fit(evidence, labels)
    return model


def evaluate(labels, predictions):
    """
    Given a list of actual labels and a list of predicted labels,
    return a tuple (sensitivity, specificity).

    Assume each label is either a 1 (positive) or 0 (negative).

    `sensitivity` should be a floating-point value from 0 to 1
    representing the "true positive rate": the proportion of
    actual positive labels that were accurately identified.

    `specificity` should be a floating-point value from 0 to 1
    representing the "true negative rate": the proportion of
    actual negative labels that were accurately identified.
    """
    sensitivity, specificity = 0, 0
    for i in range(len(labels)):
        if labels[i] != 1:
            print('asdasd', i, end=" ")
        if labels[i] == 1 and predictions[i] == 1:
            sensitivity += 1
        if labels[i] == 0 and predictions[i] == 0:
            specificity += 1
    sensitivity = sensitivity / len(labels)
    specificity = specificity / len(labels)
    return sensitivity, specificity


if __name__ == "__main__":
    main()
