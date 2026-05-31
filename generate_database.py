import json
import random

def generate_dense_dataset():
    # Set seed so the dataset is the same every time you run it
    random.seed(42)
    dataset = []
    doc_id = 1
    
    # 1. DENSE TARGET DOCUMENTS (Embedded with the exact answers for the evaluation)
    targets = [
        {
            "category": "Amenities", 
            "content": "The Grand Plaza Hotel is a premium property that prides itself on world-class facilities. The lobby features a 24-hour concierge desk and a complimentary welcome drink station. For fitness enthusiasts, the hotel boasts a state-of-the-art gym equipped with Peloton bikes and a heated indoor swimming pool. Most importantly for corporate travelers, all guests at the Grand Plaza receive high-speed free WiFi and complimentary breakfast served daily in the main dining hall from 6:00 AM to 10:30 AM. Valet parking is also available for an additional nightly fee."
        },
        {
            "category": "Policies", 
            "content": "Guest policies at Hotel X are designed to ensure a streamlined experience for all visitors. Check-in begins promptly at 3:00 PM, and checkout is required by 11:00 AM. A valid government-issued photo ID and a major credit card are required upon arrival for incidental charges. Regarding booking modifications, the cancellation policy of Hotel X requires guests to cancel their reservation at least 48 hours prior to the scheduled check-in time for a full refund. Late cancellations at Hotel X incur a fee of one night's stay. Furthermore, the property maintains a strict no-smoking policy across all indoor areas."
        },
        {
            "category": "Location Details", 
            "content": "Situated on the pristine coastline, Sunset Beach Resort is a highly rated property located directly near the beach. It consistently receives excellent reviews for its stunning ocean views, easy beach access, and outstanding customer service. Guests can walk straight from the lobby onto the white sands within two minutes. The surrounding neighborhood is vibrant, featuring a variety of seafood restaurants, local surf shops, and a vibrant boardwalk. The international airport is a convenient 25-minute drive away, and the resort offers a dedicated shuttle service."
        },
        {
            "category": "Guest Reviews",
            "content": "I recently stayed at the Sunset Beach Resort for a long weekend and it exceeded all my expectations. The check-in process was smooth and the staff went out of their way to accommodate our early arrival. I had an amazing time at Sunset Beach Resort! It definitely has excellent reviews for a reason, and being right near the beach was the highlight of our trip. The only minor downside was that the on-site restaurant gets very busy during dinner hours, so I highly recommend making a reservation in advance."
        }
    ]
    
    for t in targets:
        dataset.append({"id": f"doc_{doc_id}", "category": t["category"], "content": t["content"]})
        doc_id += 1

    # 2. GENERATE DENSE FILLER DATA
    hotels = ["Mountain View Inn", "City Center Suites", "Riverside Lodge", "Airport Transit Hotel", "Historic Boutique Hotel"]
    
    # Target quotas based on the assignment rubric
    quotas = {
        "Hotel Descriptions": 9,  
        "Amenities": 6,           
        "Guest Reviews": 9,       
        "Policies": 6,            
        "Location Details": 6     
    }

    # Dense filler snippets to force the chunker to work
    desc_snippets = "The architecture blends modern aesthetics with local cultural elements. Rooms are spacious, featuring ergonomic workspaces and premium bedding. The management focuses heavily on eco-friendly sustainability practices, utilizing solar power and zero-waste toiletries to minimize the environmental footprint."
    amenity_snippets = "On-site facilities are extensive. Guests have unrestricted access to a wellness spa offering deep tissue massages and aromatherapy. The business center is open 24/7 with printing services and private meeting pods. A rooftop lounge opens at sunset, serving craft cocktails and small tapas plates."
    review_snippets = "The experience was largely positive. The housekeeping staff was incredibly attentive, ensuring the room was spotless every afternoon. However, the elevators were quite slow during peak morning hours. Despite that, the value for the money is exceptional and I would gladly book another stay here in the future."
    policy_snippets = "Standard property rules apply. Guests traveling with pets must pay a non-refundable cleaning deposit of $50 per stay, restricted to dogs under 40 lbs. Quiet hours are enforced strictly between 10:00 PM and 7:00 AM in all residential corridors. Management reserves the right to refuse service to anyone violating these terms."
    location_snippets = "The area is perfect for urban explorers. It sits just three blocks away from the central transit hub, providing immediate access to the subway and regional trains. Several historic monuments and a major shopping district are within a 15-minute walking radius. The neighborhood is well-lit and heavily patrolled, making it extremely safe for evening walks."

    for category, count in quotas.items():
        for _ in range(count):
            hotel = random.choice(hotels)
            if category == "Hotel Descriptions":
                content = f"{hotel} is a well-known establishment catering to a diverse range of global travelers. {desc_snippets} Overall, it maintains a solid reputation in the hospitality industry."
            elif category == "Amenities":
                content = f"At {hotel}, comfort is a top priority. {amenity_snippets} Families will also appreciate the dedicated children's play area located on the ground floor."
            elif category == "Guest Reviews":
                content = f"A recent guest left the following feedback regarding their stay at {hotel}: '{review_snippets}' This sentiment is echoed by many frequent visitors."
            elif category == "Policies":
                content = f"Before booking at {hotel}, guests should be aware of the operational guidelines. {policy_snippets} Please consult the front desk for any specific inquiries."
            elif category == "Location Details":
                content = f"The geographic positioning of {hotel} is highly strategic. {location_snippets} Taxis and ride-share services are also abundantly available at the main entrance."
                
            dataset.append({"id": f"doc_{doc_id}", "category": category, "content": content})
            doc_id += 1

    # 3. SAVE THE DATASET
    with open("hotel_dataset.json", "w") as f:
        json.dump(dataset, f, indent=4)
        
    print(f"✅ Generated dense 'hotel_dataset.json' with {len(dataset)} documents.")

if __name__ == "__main__":
    generate_dense_dataset()