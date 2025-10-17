#Scenario: Analyze an athlete’s metrics for training and nutrition planning.
#
#Required Inputs:
#
#Name
#Weight (kg), height (m), age (years)
#Gender (M/F)
#Sport type (1-3: 1=Endurance, 2=Strength, 3=Mixed)
#Training hours per week
#Protein intake (grams per day)
name = input('enter your name: ')
weight = int("Enter your weight: ")
age = int(input("enter your age "))
height = int(input("enter your height "))
gender = int(input ("enter your gender ")) 
sport_type = int(input('enter your sport type'))
training_hours_per_week = int(input("training hours per week "))
protein_intake = int(input('enter your protein garams per day '))
#Current body fat percentage
current_body_fat_percetage = int(input("enter your fat percentage "))
#Target body fat percentage
target_body_fat_percentage = int(input('enter your target body fat percentage'))
#Calculations Required:

#
#BMI: weight / (height ** 2)
bmi = weight / (height **2)
#BMR: (Use same gender-based formulas as Variant 1)
# Men: 88.362 + (13.397 × weight) + (4.799 × height × 100) - (5.677 × age)
bmr_men = 88.362+(13.397 * weight) + (4.799 * height * 100) - (5.677 * age)
# Women: 447.593 + (9.247 × weight) + (3.098 × height × 100) - (4.330 × age)
bmr_women = 447.593 + (9.247 * weight) + (3.098 * height * 100) - (4.330 * age)
# Use boolean arithmetic to select correct formula
            # True (1)                     # False (0) 
bmr = ... # (gender == "M`") * bmr_men + (gender == "F") * bmr_women
#Sport multipliers: 1.8, 1.9, 2.0 (for types 1-3)
sport_multipliers = 1.8, 1.9, 2.0 ('for type 1-3')
#Use: multiplier = (sport==1)*1.8 + (sport==2)*1.9 + (sport==3)*2.
use = multiplier = ('sport==1')*1.8 + ('sport==2')*1.9 + ('sport==3')*2.
#Athlete TDEE: BMR × sport_multiplier
athlete_tdee =  bmr * ('spoprt_multiplier') 
#Lean body mass: weight × (1 - body_fat_percentage / 100)
lean_body_mass = weight * (1)
#Fat mass: weight - lean_body_mass
#Recommended protein: lean_body_mass × 2.2 (grams/day for athletes)
#Protein adequacy ratio: protein_intake / recommended_protein
#Body fat to lose/gain: (current_body_fat - target_body_fat) × weight / 100
#Athletic Status Indicators (all displayed as True/False):
#
#General Metrics:
#
#BMI appropriate for athlete: bmi >= 20 and bmi <= 27
#Training volume adequate: training_hours >= 5
#Body Fat Categories (gender-specific using boolean arithmetic): 3. Current body fat in athlete range:
#
#Calculate male_range: current_bf >= 6 and current_bf <= 17
#Calculate female_range: current_bf >= 16 and current_bf <= 24
#Result: (is_male * male_range) + (is_female * female_range) gives 1 or 0, convert to bool
#Target body fat realistic:
#Same gender-specific approach for target
#Nutrition: 5. Protein intake sufficient: protein_adequacy_ratio >= 0.9 and protein_adequacy_ratio <= 1.2 6. Protein intake low: protein_adequacy_ratio < 0.9 7. Protein intake high: protein_adequacy_ratio > 1.2
#
#Performance Status: 8. Performance ready: (current_bf in range) and training_adequate and protein_sufficient
#
#Output Requirements:
#
#Athlete profile (name, gender, age, sport type)
#Physical measurements:
#Weight, height, BMI
#Current and target body fat percentages
#Body composition:
#Lean body mass
#Fat mass
#Body fat to lose/gain
#Metabolic calculations:
#BMR
#Sport type and multiplier
#Athlete TDEE
#Nutrition analysis:
#Current protein intake
#Recommended protein
#Protein adequacy ratio
#Training: hours per week
#All athletic status indicators (8 True/False values)