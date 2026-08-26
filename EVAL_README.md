# RobustCap Evaluation Setup & Workflow

This document provides a high-level overview ("upar upar se") of the datasets required for the RobustCap experiments, their exact sizes, and how the automated evaluation process works based on your machine's hardware.

## 1. Datasets & Required Downloads

> [!IMPORTANT]
> Download the following files manually and place them in the correct directories before starting the automated scripts.

### COCO 2014 Validation Images
*   **Description:** The MSCOCO dataset is the standard benchmark for image captioning. We only need the validation split (~40,000 images) to test the model's performance without having to download the massive training set.
*   **Size:** **~6.2 GB**
*   **Download Link:** [val2014.zip](http://images.cocodataset.org/zips/val2014.zip)
*   **Where to put it:** Extract the contents and place all `.jpg` images directly in the `data/images/` directory.

### RobustCap Datastore (Top-7 Captions)
*   **Description:** RobustCap searches a database for "clues" (similar captions) to help it generate its final text. This file contains the pre-computed Top-7 retrieved captions for every image.
*   **Size:** **~405 MB**
*   **Download Link:** [Google Drive Link](https://drive.google.com/file/d/1Eb5T5vHat1FeWKJ9FNCN8seSp0MHH913/view)
*   **Where to put it:** Download and rename it to `retrieved_caps_resnet50x64.json`, placing it in the `datastore/` directory.

### (Optional) NoCaps and VizWiz Datasets
*   **Size:** NoCaps (~1.3 GB), VizWiz (~10 GB)
*   **NoCaps Link:** [nocaps.org/download](https://nocaps.org/download)
*   **VizWiz Link:** [vizwiz.org/tasks-and-datasets/image-captioning](https://vizwiz.org/tasks-and-datasets/image-captioning/)
*   **Where to put it:** Place the validation images inside the `data/images/` directory alongside the COCO images.

---

## 2. Hardware Profiling & Estimated Time

I checked your computer's configuration to give you a realistic time estimate for running these tests:
*   **Processor:** Intel(R) Core(TM) Ultra 7 155H
*   **Graphics:** Intel(R) Arc(TM) Graphics
*   **RAM:** 32 GB

> [!WARNING]
> **CPU vs GPU Execution:** Because the standard PyTorch library is optimized for NVIDIA (CUDA) graphics cards, the AI models (CLIP and OPT-350M) will most likely run entirely on your **Intel CPU**. While your Intel Core Ultra 7 is very powerful, running AI text generation on a CPU for 40,000 images takes a significant amount of time.

### Estimated Processing Times (CPU execution):
1.  **Phase A: Feature Extraction (CLIP Model)**
    *   *What it does:* Analyzes all 40,000 images and converts them into mathematical features.
    *   *Estimated Time:* **~1 to 2 Hours**
2.  **Phase B: Inference (Running the AI Model)**
    *   *What it does:* Uses the OPT-350M model to generate 40,000 captions.
    *   *Estimated Time:* Generating one caption might take ~1.5 to 2 seconds on your CPU. For 40,000 images, one full test pass will take approximately **16 to 22 Hours**. Running all 3 tests (Normal, Sample, Noise) could take **~2.5 days of continuous running**.
3.  **Phase C: Scoring (CIDEr & BLEU4)**
    *   *What it does:* Compares your results against the human annotations.
    *   *Estimated Time:* **~5 Minutes** (very fast).

---

## 3. The Automated Workflow (High Level)

Once your downloads are complete, here is how I will automatically test the model:

1.  **Run Feature Extraction:** Execute `python src/extract_features.py` to get the image features.
2.  **Generate Captions (Inference):** The agent will run the `infer.py` script to generate captions in three different ways:
    *   **Normal Test (`--order default`):** The model uses the absolute best Top-K retrieved captions as clues.
    *   **Improved Sample-K Test (`--order sample`):** Evaluates the model using the sample-k ordering strategy described in the research paper.
    *   **Noise Test (`--order c-samplek`):** Tests the model's robustness by forcing it to look at random/noisy text clues instead of the best ones.
3.  **Evaluate:** Run the official MSCOCO evaluation script (`src/run_eval.py`) to calculate the final **CIDEr** and **BLEU4** scores so you can compare them directly with the paper!
