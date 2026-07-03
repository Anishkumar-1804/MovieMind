import pandas as pd
import os
import random

def generate_indian_movies():
    tamil_actors = ["Rajinikanth", "Kamal Haasan", "Vijay", "Ajith Kumar", "Suriya", "Vikram", "Dhanush", "Karthi", "Sivakarthikeyan", "Vijay Sethupathi", "Silambarasan", "Jayam Ravi", "Vishal", "Arya", "Jiiva", "Prabhu", "Karthik", "Arvind Swamy", "Madhavan", "Prasanth"]
    tamil_actresses = ["Nayanthara", "Trisha", "Samantha", "Keerthy Suresh", "Jyothika", "Simran", "Sneha", "Asin", "Tamannaah", "Shruti Haasan", "Hansika Motwani", "Kajal Aggarwal", "Amala Paul", "Anushka Shetty", "Raashii Khanna", "Priya Bhavani Shankar"]
    tamil_directors = ["Mani Ratnam", "Shankar", "K. Balachander", "Bharathiraja", "Balu Mahendra", "Mahendran", "Gautham Vasudev Menon", "Selvaraghavan", "Vetrimaaran", "Pa. Ranjith", "Karthik Subbaraj", "Lokesh Kanagaraj", "Atlee", "Nelson Dilipkumar", "H. Vinoth", "K. S. Ravikumar", "Sundar C", "Hari", "Siruthai Siva", "A. R. Murugadoss"]
    
    hindi_actors = ["Shah Rukh Khan", "Salman Khan", "Aamir Khan", "Amitabh Bachchan", "Hrithik Roshan", "Ranbir Kapoor", "Ranveer Singh", "Akshay Kumar", "Ajay Devgn", "Varun Dhawan"]
    hindi_directors = ["Rajkumar Hirani", "Karan Johar", "Sanjay Leela Bhansali", "Zoya Akhtar", "Rohit Shetty", "Anurag Kashyap"]
    
    genres = ["Action, Drama", "Comedy, Romance", "Action, Thriller", "Crime, Drama", "Romance, Drama", "Action, Comedy", "Horror, Comedy", "Sci-Fi, Action", "Family, Drama", "Adventure, Fantasy"]
    
    title_prefixes = ["Kadhal", "Veera", "Singam", "Thalapathy", "Kodi", "Muthu", "Padayappa", "Basha", "Annan", "Thambi", "Kutti", "Puli", "Vettai", "Thiruttu", "Pudhiya", "Azhagiya", "Chennai", "Madurai", "Kovai", "Thiruvizha"]
    title_suffixes = ["Desam", "Mannan", "Payal", "Kuruvi", "Raja", "Rani", "Nayakan", "Rasigan", "Kaviyam", "Geetham", "Nila", "Kaatru", "Mazhai", "Veyil", "Pookal", "Kanavu", "Ninaivu", "Sathiyam", "Vetri", "Kodi"]
    
    plot_templates = [
        "A young man from a village goes to the city to find work and ends up fighting a corrupt {villain_type}.",
        "Two childhood friends fall in love but face opposition from their families due to {conflict}.",
        "An honest police officer takes on a ruthless gangster who has taken control of {location}.",
        "A regular college student discovers a hidden talent for {talent} and uses it to win the national championship.",
        "In a small town, a group of youngsters uncover a massive conspiracy involving {issue}.",
        "A man with a mysterious past arrives in a new city and slowly reveals his true identity to save {save_target}.",
        "A hilarious series of misunderstandings ensues when two look-alikes swap lives in {location}.",
        "An ambitious politician will stop at nothing to gain power, but meets his match in a righteous {hero_profession}.",
        "A spine-chilling horror comedy where a family moves into a haunted house only to befriend the ghosts.",
        "A sci-fi action thriller where a scientist invents a time machine to prevent a catastrophic event in {location}."
    ]
    
    villain_types = ["politician", "businessman", "landlord", "smuggler", "mafia boss"]
    conflicts = ["caste differences", "financial status", "past rivalry", "misunderstandings", "societal norms"]
    locations = ["Chennai", "Madurai", "Coimbatore", "Tirunelveli", "a remote village", "Mumbai", "Delhi"]
    talents = ["martial arts", "hacking", "dance", "sports", "singing"]
    issues = ["illegal mining", "corporate greed", "medical scams", "educational mafia", "water scarcity"]
    save_targets = ["his family", "the city", "an orphanage", "his lady love", "the nation"]
    hero_professions = ["journalist", "activist", "lawyer", "farmer", "teacher"]

    data = []
    
    # Generate 10000 movies
    for i in range(1, 10001):
        # 80% Tamil, 20% Hindi/Other to fulfill "majorly tamil based datas"
        is_tamil = random.random() < 0.80
        
        if is_tamil:
            director = random.choice(tamil_directors)
            actor1 = random.choice(tamil_actors)
            actor2 = random.choice(tamil_actresses)
            cast = f"{actor1}, {actor2}, {random.choice(tamil_actors + ['Prakash Raj', 'Santhanam', 'Vadivelu', 'Soori', 'Yogi Babu'])}"
            title = f"{random.choice(title_prefixes)} {random.choice(title_suffixes)}"
            # Avoid duplicate titles by adding a number occasionally if needed, but given the combinations, it's mostly fine. 
            # We will append the ID to make it unique if we want, but let's just add a random year or word.
            title = f"{title} {random.choice(['', '', '2', 'Returns', 'The Beginning', 'Chapter 1'])}".strip()
        else:
            director = random.choice(hindi_directors)
            actor1 = random.choice(hindi_actors)
            actor2 = random.choice(["Deepika Padukone", "Alia Bhatt", "Katrina Kaif", "Kareena Kapoor", "Priyanka Chopra"])
            cast = f"{actor1}, {actor2}, {random.choice(['Boman Irani', 'Anupam Kher', 'Paresh Rawal', 'Nawazuddin Siddiqui'])}"
            title = f"{random.choice(['Dil', 'Pyaar', 'Kabhi', 'Ek', 'Mera', 'Apna'])} {random.choice(['Deewana', 'Hai', 'Hota', 'Tha', 'Khiladi', 'Hero'])}"
            title = f"{title} {random.choice(['', '', '2', 'Returns'])}".strip()
            
        genre = random.choice(genres)
        
        # Generate Plot
        plot_template = random.choice(plot_templates)
        overview = plot_template.format(
            villain_type=random.choice(villain_types),
            conflict=random.choice(conflicts),
            location=random.choice(locations),
            talent=random.choice(talents),
            issue=random.choice(issues),
            save_target=random.choice(save_targets),
            hero_profession=random.choice(hero_professions)
        )
        
        # Ensure unique title by appending an ID
        title = f"{title} ({2000 + (i % 24)}) - #{i}"

        data.append({
            "movie_id": i,
            "title": title,
            "genre": genre,
            "director": director,
            "cast": cast,
            "overview": overview
        })
    
    df = pd.DataFrame(data)
    
    os.makedirs('data', exist_ok=True)
    csv_path = 'data/indian_movies.csv'
    df.to_csv(csv_path, index=False)
    print(f"Dataset generated successfully at {csv_path} with {len(df)} movies.")

if __name__ == "__main__":
    generate_indian_movies()
