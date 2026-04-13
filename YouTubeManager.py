import json

# loading file from different txt
def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []

# Helper method that help us to save data 
def save_data_vedios(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)

#method {enumerate this function help i indexing }
def List_all_videos(videos):
    print("\n")
    print("*" * 80)
    for index,videos in enumerate(videos, start = 1):
        print(f"{index}. {videos['name']} Duration: {videos['time']}")
    print("\n")
    print("*" * 80)
    

#add video
def add_video(videos):
    nmae = input("Enter video Name: ")
    time = input("Enter video Time: ")
    videos.append({"name" : nmae , "time" : time})
    save_data_vedios(videos)


#update video
def update_video(videos):
    List_all_videos(videos)
    index =int(input("Enter the video number to update: "))
    if 1 <= index <= len(videos):
        name = input("Enter the new video Name: ")
        time = input("Enter the new video Tame: ")
        videos[index-1] = {'name': name, 'time' : time}
        save_data_vedios(videos)
    else:
        print("Invalid index selected")

# videos[index-1] = because index start from 1 and actull value is 0


def delete_videos(videos): 
    List_all_videos(videos)
    index = int(input("Enter the index you Want to deleted: "))
    if 1 <=  index <= len(videos):
        del videos[index-1]
        save_data_vedios(videos)
    print("Invalid video index selected")


def main():
    videos = load_data()
    while True:
        print("\n Youtube Manager | choose an option ") 
        print("1. List all YouTube videos ")
        print("2. Add a YouTube video ")
        print("3. Update a YouTube video details ")
        print("4. Delete a YouTube video ")
        print("5. Exit the app ")
        choice = input("Enter your choice: ")
        

#this is other way of compare data like if else
        match choice: 
            case "1":
                List_all_videos(videos)
            case "2":
                add_video(videos)
            case "3":
                update_video(videos)
            case "4":
                delete_videos(videos)
            case "5":
                break
            case _:
                print("Invalid Choice")

#this line helping method it meand ye name jaha bhi main funnction hai usse run kar do
if __name__ == "__main__":
    main()



# manipulate  list 
# assine a variable to youtube.txt