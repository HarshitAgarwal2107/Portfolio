import os

files = ['index.html', 'resume.html', 'script.js']

for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()

    content = content.replace('vaibhavmittal55552@gmail.com', 'harshitagarwal2107@gmail.com')
    content = content.replace('Vaibhav Mittal', 'Harshit Agarwal')
    content = content.replace('Vaibhav_Mittal', 'Harshit_Agarwal')
    content = content.replace('Vaibhav', 'Harshit')
    content = content.replace('vaibhav', 'harshit')
    content = content.replace('VAIBHAV', 'HARSHIT')

    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)

print("Replacement complete.")
