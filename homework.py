import requests
import sys

API_URL= 'https://bored-api.appbrewery.com/'

def get_random_activity():
  response = requests.get(API_URL)
  if response.status_code == 200:
    data = response.json()
    print(f"""
      Random Activity Suggestion:
      Activity: {data['activity']}
      Type: {data['type']}
      Participants:{data['participants']}
      Ready to try it?
      """)
  else:
    print("failed to fetch activity")


def get_activity_by_type():
  print(f"""
  here are activity types you can choose from:
  1. Education
  2. Recreational
  3. Social 
  4. diy 
  5. charity 
  6. cooking 
  7. relaxation 
  8. music 
  9. busywork
""")
  activity_type = input("Type out your activity choice:")
  url = f"{API_URL}?type={activity_type}"
  response = requests.get(url)
  if response.status_code == 200:
      data = response.json()
      if 'activity' in data:
         print(f"""
      Random Activity Suggestion:
      Activity: {data['activity']}
      Type: {data['type']}
      Participants:{data['participants']}
      Ready to try it?
      """)
      else:
          print(f"no activity found for {activity_type}. Try another one ")
  else:
      print('failed to fetch activity')
def show_menu():
    """Display the main menu"""
    print("\nBored Activity Finder")
    print("=" * 21)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. Save my favorite activities")
    print("5. View my saved activities")
    print("6. Exit")

def main():
    """Main function with menu loop"""
    print("Welcome to the Bored Activity Finder!")
    
    while True:
        show_menu()
        
        try:
            choice = input("\nChoose an option (1-7): ")
            
            if choice == '1':
                get_random_activity()
            elif choice == '2':
                get_activity_by_type()
            elif choice == '3':
                get_activity_by_participants()
            elif choice == '4':
                get_quick_activity()
            elif choice == '5':
                save_favorite_activity()
            elif choice == '6':
                view_saved_activities()
            elif choice == '7':
                print("Thanks for using Bored Activity Finder!")
                break
            else:
                print("Invalid choice! Please choose 1-7.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break

if __name__ == "__main__":
    main()
