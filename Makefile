setup:
	pip install -r requirements.txt

serve:
	streamlit run app/app.py

test:
	pytest
