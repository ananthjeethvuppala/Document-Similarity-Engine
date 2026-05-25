from modules.cleaner import clean_text
from modules.vectorizer import vectorize_texts
from modules.similarity import calculate_similarity
from modules.keyword_checker import find_missing_keywords

def read_file(file_path):
    with open(file_path, 'r', encoding="utf-8") as file:
        return file.read()
mode = input(
    "Choose mode:\n1. Document Similarity\n2. Resume Checker\nEnter 1 or 2: "
)

if mode == '1':
    text1 = read_file("documents/doc1.txt")
    text2 = read_file("documents/doc2.txt")
elif mode == '2':
    text1 = read_file("documents/resume.txt")
    text2 = read_file("documents/job_description.txt")
else:
    print("Invalid mode selected. Please enter 1 or 2.")
    exit()  


cleaned_text1 = clean_text(text1)
cleaned_text2 = clean_text(text2)

vectors = vectorize_texts(cleaned_text1, cleaned_text2)
similarity = calculate_similarity(vectors)

print(vectors.toarray())
print(f"Similarity: {similarity:.2f}%")

if mode == '2':
    missing_keywords = find_missing_keywords(cleaned_text1, cleaned_text2)
    print("Missing Keywords:")
    for keyword in missing_keywords:
        print(f"- {keyword}")