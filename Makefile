.PHONY: install fetch-catalog fetch-lightcurves preprocess \
        train-baseline train-multimodal calibrate evaluate \
        dashboard test lint

install:
	conda env create -f environment.yml

fetch-catalog:
	python -m toi_triage.data.catalog

fetch-lightcurves:
	python -m toi_triage.data.lightcurves

preprocess:
	python -m toi_triage.preprocess.detrend && \
	python -m toi_triage.preprocess.views && \
	python -m toi_triage.preprocess.centroids

preprocess-kepler:
	python -m toi_triage.preprocess.pipeline

train-baseline:
	python -m toi_triage.train

train-multimodal:
	python -m toi_triage.train

calibrate:
	python -m toi_triage.eval.calibration

evaluate:
	python -m toi_triage.eval.operational

dashboard:
	streamlit run src/dashboard/app.py

test:
	pytest tests/ -v

lint:
	ruff check src/ tests/
	mypy src/
