# Charlson Comorbidity Index (CCI) Classifier

A Python-based NLP tool for calculating the Charlson Comorbidity Index from clinical text using BioBERT for medical entity recognition and spaCy for negation detection.

## Features

- Extracts medical conditions from clinical text
- Handles negated conditions (e.g., "no history of diabetes")
- Maps conditions to CCI categories with appropriate weights
- Calculates both standard CCI and Age-Adjusted CCI (AACCI) scores
- Supports synonym matching for medical terminology
- Processes both structured and unstructured clinical notes

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/cci-classifier.git
cd cci-classifier
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Example
```python
from cci_classifier import CCIClassifier

classifier = CCIClassifier()
text = "Patient has diabetes and chronic kidney disease but no cancer."
result = classifier.process_text(text, age=65)

print(f"CCI Score: {result['cci_score']}")
print(f"Age-Adjusted CCI: {result['aacci_score']}")
print(f"Matched Conditions: {result['matched_conditions']}")
```

### Running the Example
```bash
python cci_classifier.py
```

### Sample Output
```
Clinical Text:
Patient is a 65-year-old male with history of:
- Myocardial infarction in 2010
- Type 2 diabetes with diabetic retinopathy
- Chronic kidney disease stage 3
- No history of stroke or cancer
- Rheumatoid arthritis

Results:
Extracted Diseases: ['myocardial infarction', 'type 2 diabetes with diabetic retinopathy', 'chronic kidney disease stage 3', 'rheumatoid arthritis']
Matched CCI Conditions: ['myocardial infarction', 'diabetes with complications', 'chronic kidney disease', 'rheumatologic disease']
CCI Score: 6
Age-Adjusted CCI Score: 8
```

## API Reference

### CCIClassifier

#### Methods

- `process_text(text, age=0)`: Processes clinical text and returns CCI scores
  - `text` (str): Clinical text to analyze
  - `age` (int): Patient age for age-adjusted calculation (optional)
  - Returns: Dictionary with results

#### Return Values

The `process_text` method returns a dictionary containing:
- `extracted_diseases`: List of diseases found in text
- `matched_conditions`: List of CCI conditions matched
- `cci_score`: Standard CCI score
- `aacci_score`: Age-adjusted CCI score (if age provided)

## CCI Conditions and Weights

| Condition | Weight |
|-----------|--------|
| Myocardial infarction | 1 |
| Congestive heart failure | 1 |
| Peripheral vascular disease | 1 |
| Cerebrovascular disease | 1 |
| Dementia | 1 |
| Chronic pulmonary disease | 1 |
| Rheumatic disease | 1 |
| Peptic ulcer disease | 1 |
| Mild liver disease | 1 |
| Diabetes without chronic complication | 1 |
| Diabetes with chronic complication | 2 |
| Hemiplegia or paraplegia | 2 |
| Renal disease | 2 |
| Any malignancy | 2 |
| Moderate or severe liver disease | 3 |
| Metastatic solid tumor | 6 |
| AIDS/HIV | 6 |

## Limitations

1. Accuracy depends on the quality of input clinical text
2. May not recognize rare or very specific medical terms
3. Age adjustment follows standard CCI methodology
4. Performance may vary with complex medical narratives
5. Requires initial model download (BioBERT and spaCy models)
6. Currently supports English language only

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Citation

If you use this tool in your research, please cite:

1. Charlson, M. E., et al. (1987). A new method of classifying prognostic comorbidity in longitudinal studies. *Journal of Chronic Diseases*, 40(5), 373-383.

2. Alsentzer, E., et al. (2019). Publicly Available Clinical BERT Embeddings. *Proceedings of the 2nd Clinical Natural Language Processing Workshop*, 72-78.

## Acknowledgments

- BioBERT model by Emily Alsentzer et al.
- spaCy and negspacy libraries for NLP processing
- Original Charlson Comorbidity Index methodology
```

This Markdown file includes:
- Proper header formatting
- Code blocks with syntax highlighting
- Table for CCI conditions
- Links to external resources
- Proper section hierarchy
- Sample output formatting
- Citation references
- License and contribution guidelines

To use this file:
1. Save it as `README.md` in your project root directory
2. GitHub will automatically render it when you push to your repository
3. The formatting will display properly on GitHub and other Markdown viewers