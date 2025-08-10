# main.py
from fetch_data import fetch_user_profile
from analyze_data import analyze_profile_data
from visualize import plot_problem_distribution

def main():
    username = input("Enter LeetCode username: ")
    try:
        raw_data = fetch_user_profile(username)
        profile = analyze_profile_data(raw_data)
        
        print("\n📊 LeetCode Profile Summary:")
        for key, val in profile.items():
            print(f"{key}: {val}")

        plot_problem_distribution(profile)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
