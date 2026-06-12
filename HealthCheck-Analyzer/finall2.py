#rafeef
def read_file(file_name):
    patients = []

    try:
        file = open(file_name, 'r')
        for line in file:
            parts = line.split(',')
            if len(parts) == 4:
                name = parts[0]
                gender = parts[1]
                test_type = parts[2]
                result = float(parts[3])
                patients.append({
                    'name': name,
                    'gender': gender,
                    'test': test_type,
                    'result': result
                })
        file.close()
    except:
        print("File not found.")
        exit()
    return patients

def display_statistics(patients):
    tests = {'D1': [], 'D2': [], 'D3': []}
    for p in patients:
        tests[p['test']].append(p['result'])

    print("\nTotal samples per test:")
    for test, results in tests.items():
        print(f"{test}: {len(results)} samples")

    print("\nAverage values per test (separately for men and women):")
    genders = {'M': [], 'F': []}
    for p in patients:
        genders[p['gender']].append(p['result'])

    for gender, results in genders.items():
        avg = sum(results) / len(results) if results else 0
        print(f"Gender {gender}: {avg:.2f}")

def abnormal_values(patients):
    print("\nAbnormal values:")
    for p in patients:
        if (
            (p['test'] == 'D1' and not (30 <= p['result'] <= 100)) or
            (p['test'] == 'D2' and not (5 <= p['result'] <= 15)) or
            (p['test'] == 'D3' and not (p['result'] > 10))
        ):
            print(f"{p['name']} - {p['test']} - {p['result']}")

def main():
    file_name = input("Enter the file name: ")
    patients = read_file(file_name)

    while True:
        print("\nChoose an option:")
        print("1. Display statistics")
        print("2. Display abnormal values")
        print("3. Exit")
        choice = input("Your choice: ")

        if choice == '1':
            display_statistics(patients)
        elif choice == '2':
            abnormal_values(patients)
        elif choice == '3':
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
