import zipfile
with zipfile.ZipFile('student-placement-prediction-dataset-2026.zip','r') as zip_ref:
    zip_ref.extractall('Placements Data')

