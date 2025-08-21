import json
import os

# Folder where the JSON files will be saved
required_skills_folder = "required_skills"
os.makedirs(required_skills_folder, exist_ok=True)

# Developer's required skills
developer_skills = ["Java", "Python", "JavaScript", "SQL", "Git", "REST APIs"]
developer_file_path = os.path.join(required_skills_folder, "developer.json")
with open(developer_file_path, "w") as developer_file:
    json.dump({"skills": developer_skills}, developer_file, indent=4)

# Engineer's required skills
engineer_skills = ["Python", "C++", "Java", "Problem Solving", "Algorithms", "Database Design"]
engineer_file_path = os.path.join(required_skills_folder, "engineer.json")
with open(engineer_file_path, "w") as engineer_file:
    json.dump({"skills": engineer_skills}, engineer_file, indent=4)

# Architect's required skills
architect_skills = ["System Architecture", "Cloud Computing", "Microservices", "Design Patterns", "Java", "Python"]
architect_file_path = os.path.join(required_skills_folder, "architect.json")
with open(architect_file_path, "w") as architect_file:
    json.dump({"skills": architect_skills}, architect_file, indent=4)

# Cloud Specialist's required skills
cloud_skills = ["AWS", "Azure", "Google Cloud", "Cloud Security", "Terraform", "Docker", "Kubernetes"]
cloud_file_path = os.path.join(required_skills_folder, "cloud.json")
with open(cloud_file_path, "w") as cloud_file:
    json.dump({"skills": cloud_skills}, cloud_file, indent=4)

# Designer's required skills
designer_skills = ["UI/UX Design", "Figma", "Sketch", "HTML", "CSS", "JavaScript", "Wireframing"]
designer_file_path = os.path.join(required_skills_folder, "designer.json")
with open(designer_file_path, "w") as designer_file:
    json.dump({"skills": designer_skills}, designer_file, indent=4)

# DevOps Engineer's required skills
devops_skills = ["Docker", "Kubernetes", "CI/CD", "Jenkins", "Linux", "Terraform", "AWS", "Cloud Infrastructure"]
devops_file_path = os.path.join(required_skills_folder, "devops.json")
with open(devops_file_path, "w") as devops_file:
    json.dump({"skills": devops_skills}, devops_file, indent=4)

# Data Analyst's required skills
data_skills = ["Data Analysis", "Python", "SQL", "Machine Learning", "Statistics", "Pandas", "TensorFlow"]
data_file_path = os.path.join(required_skills_folder, "data.json")
with open(data_file_path, "w") as data_file:
    json.dump({"skills": data_skills}, data_file, indent=4)

print("JSON files for each job title created successfully!")
