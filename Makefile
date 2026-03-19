setup:
	pip install -r requirements.txt

serve:
	python -m streamlit run app/app.py

test:
	python -m pytest
