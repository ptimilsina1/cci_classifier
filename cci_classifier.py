import spacy
from transformers import BertTokenizer, BertForSequenceClassification, pipeline
from negspacy.negation import Negex
import re
import torch

class CCIClassifier:
    def __init__(self):
        # Load models
        self.tokenizer = BertTokenizer.from_pretrained('emilyalsentzer/Bio_ClinicalBERT')
        self.model = BertForSequenceClassification.from_pretrained('emilyalsentzer/Bio_ClinicalBERT')
        self.nlp_ner = pipeline("ner", model=self.model, tokenizer=self.tokenizer)
        
        # Load spaCy with negation detection
        self.nlp_neg = spacy.load("en_core_web_sm")
        self.nlp_neg.add_pipe("negex", config={"ent_types": ["DISEASE"]})
        
        # CCI diseases and weights
        self.cci_diseases = {
            'myocardial infarction': 1,
            'diabetes': 1,
            'chronic kidney disease': 2,
            'stroke': 2,
            'cancer': 6,
            'peripheral vascular disease': 1,
            'dementia': 1,
            'chronic lung disease': 1,
            'rheumatologic disease': 1,
            'liver disease': 1,
            'peptic ulcer disease': 1,
            'diabetes with complications': 2,
            'hemiplegia': 2,
            'renal disease': 2,
            'malignant tumor': 6,
            'metastatic cancer': 6,
            'leukemia': 6,
            'lymphoma': 6,
            'aids': 6,
            'severe liver disease': 3,
            'pulmonary disease': 1,
            'moderate to severe rheumatoid arthritis': 1
        }
        
        # Create synonym mapping
        self.synonym_map = self._create_synonym_map()
    
    def _create_synonym_map(self):
        """Create a synonym mapping for CCI conditions"""
        mapping = {}
        for condition in self.cci_diseases:
            # Add base condition
            mapping[condition] = condition
            # Add common variations
            if condition == 'myocardial infarction':
                mapping['heart attack'] = condition
                mapping['mi'] = condition
            elif condition == 'diabetes':
                mapping['diabetes mellitus'] = condition
                mapping['dm'] = condition
            elif condition == 'chronic kidney disease':
                mapping['ckd'] = condition
                mapping['renal failure'] = condition
            elif condition == 'stroke':
                mapping['cerebrovascular accident'] = condition
                mapping['cva'] = condition
            elif condition == 'cancer':
                mapping['malignancy'] = condition
                mapping['carcinoma'] = condition
            elif condition == 'peripheral vascular disease':
                mapping['pvd'] = condition
            elif condition == 'chronic lung disease':
                mapping['copd'] = condition
            elif condition == 'aids':
                mapping['hiv'] = condition
        return mapping
    
    def normalize_text(self, text):
        """Normalize text for matching"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def extract_diseases_with_negation(self, text):
        """Extract diseases using BioBERT and detect negation with spaCy"""
        # Get NER results from BioBERT
        entities = self.nlp_ner(text)
        diseases = []
        current_disease = ""
        
        for entity in entities:
            if entity['entity'] == 'B-DISEASE':
                if current_disease:
                    diseases.append(current_disease.strip())
                current_disease = entity['word']
            elif entity['entity'] == 'I-DISEASE':
                current_disease += " " + entity['word']
        
        if current_disease:
            diseases.append(current_disease.strip())
        
        # Normalize diseases
        diseases = [self.normalize_text(d) for d in diseases]
        
        # Use spaCy for negation detection
        doc = self.nlp_neg(text)
        negated_entities = {self.normalize_text(ent.text) for ent in doc.ents if ent._.negex}
        
        # Filter out negated diseases
        confirmed_diseases = []
        for disease in diseases:
            # Check if disease or any part of it is negated
            if not any(negated in disease for negated in negated_entities):
                confirmed_diseases.append(disease)
        
        return confirmed_diseases
    
    def map_to_cci_condition(self, disease):
        """Map extracted disease to CCI condition"""
        # Check exact match first
        if disease in self.synonym_map:
            return self.synonym_map[disease]
        
        # Check partial matches
        for synonym, condition in self.synonym_map.items():
            if synonym in disease or disease in synonym:
                return condition
        
        return None
    
    def calculate_cci(self, diseases):
        """Calculate CCI score based on extracted diseases"""
        cci_score = 0
        matched_conditions = set()
        
        for disease in diseases:
            condition = self.map_to_cci_condition(disease)
            if condition and condition not in matched_conditions:
                cci_score += self.cci_diseases[condition]
                matched_conditions.add(condition)
        
        return cci_score, list(matched_conditions)
    
    def age_adjusted_cci(self, age, cci_score):
        """Adjust CCI score by adding age-related weight"""
        if age >= 50 and age < 60:
            return cci_score + 1
        elif age >= 60 and age < 70:
            return cci_score + 2
        elif age >= 70 and age < 80:
            return cci_score + 3
        elif age >= 80:
            return cci_score + 4
        return cci_score
    
    def process_text(self, text, age=0):
        """Process clinical text and calculate CCI scores"""
        extracted_diseases = self.extract_diseases_with_negation(text)
        cci_score, matched_conditions = self.calculate_cci(extracted_diseases)
        
        result = {
            'extracted_diseases': extracted_diseases,
            'matched_conditions': matched_conditions,
            'cci_score': cci_score
        }
        
        if age > 0:
            aacci_score = self.age_adjusted_cci(age, cci_score)
            result['aacci_score'] = aacci_score
        
        return result

def main():
    # Example usage
    classifier = CCIClassifier()
    
    clinical_text = """
    Patient is a 65-year-old male with history of:
    - Myocardial infarction in 2010
    - Type 2 diabetes with diabetic retinopathy
    - Chronic kidney disease stage 3
    - No history of stroke or cancer
    - Rheumatoid arthritis
    """
    
    print("Clinical Text:")
    print(clinical_text)
    
    result = classifier.process_text(clinical_text, age=65)
    
    print("\nResults:")
    print(f"Extracted Diseases: {result['extracted_diseases']}")
    print(f"Matched CCI Conditions: {result['matched_conditions']}")
    print(f"CCI Score: {result['cci_score']}")
    print(f"Age-Adjusted CCI Score: {result['aacci_score']}")

if __name__ == "__main__":
    main()