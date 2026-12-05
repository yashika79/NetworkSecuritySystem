import os
import sys
from datetime import datetime
from networksecurity.constant import training_pipeline

# ----------------------------------------------------------------------------------
# 1. TrainingPipelineConfig
# Purpose: Serves as the master configuration class for the entire ML pipeline run.
# It creates a unique timestamped directory inside 'Artifacts/' for every run.
# ----------------------------------------------------------------------------------
class TrainingPipelineConfig:
    def __init__(self, timestamp=datetime.now()):
        # Formats the current date and time into a string (e.g., "10_02_2026_14_08_00")
        timestamp = timestamp.strftime("%m_%d_%Y_%H_%M_%S")
        
        # Reads the base pipeline name ("NetworkSecurity") from constants
        self.pipeline_name: str = training_pipeline.PIPELINE_NAME
        
        # Reads the base artifact directory name ("Artifacts") from constants
        self.artifact_name: str = training_pipeline.ARTIFACT_DIR
        
        # Builds the full timestamped directory path: "Artifacts/10_02_2026_14_08_00"
        self.artifact_dir: str = os.path.join(self.artifact_name, timestamp)
        
        # Stores the raw timestamp string for logging/tracking purposes
        self.timestamp: str = timestamp


# ----------------------------------------------------------------------------------
# 2. DataIngestionConfig
# Purpose: Generates all local folder and file paths needed specifically for 
# downloading, storing, and splitting data during the Data Ingestion phase.
# ----------------------------------------------------------------------------------
class DataIngestionConfig:
    def __init__(self, training_pipeline_config: TrainingPipelineConfig):
        # Constructs path to data ingestion folder: "Artifacts/<timestamp>/data_ingestion"
        self.data_ingestion_dir: str = os.path.join(
            training_pipeline_config.artifact_dir, 
            training_pipeline.DATA_INGESTION_DIR_NAME
        )
        
        # Constructs feature store path: "Artifacts/<timestamp>/data_ingestion/feature_store"
        self.feature_store_dir: str = os.path.join(
            self.data_ingestion_dir, 
            training_pipeline.DATA_INGESTION_FEATURE_STORE_DIR
        )

        # Constructs the full file path to store the raw extracted CSV dataset:
        # "Artifacts/<timestamp>/data_ingestion/feature_store/UNSW_NB15_training-set.csv"
        self.feature_store_file_path: str = os.path.join(
            self.feature_store_dir, 
            training_pipeline.FILE_NAME
        )

        # Constructs ingested data folder path: "Artifacts/<timestamp>/data_ingestion/ingested"
        self.ingested_dir: str = os.path.join(
            self.data_ingestion_dir, 
            training_pipeline.DATA_INGESTION_INGESTED_DIR
        )

        # Constructs train.csv output path: "Artifacts/<timestamp>/data_ingestion/ingested/train.csv"
        self.training_file_path: str = os.path.join(
            self.ingested_dir, 
            training_pipeline.TRAIN_FILE_NAME
        )

        # Constructs test.csv output path: "Artifacts/<timestamp>/data_ingestion/ingested/test.csv"
        self.testing_file_path: str = os.path.join(
            self.ingested_dir, 
            training_pipeline.TEST_FILE_NAME
        )

        # Sets the fraction of data to reserve for testing (e.g., 0.2 = 20%)
        self.train_test_split_ratio: float = training_pipeline.DATA_INGESTION_TRAIN_TEST_SPLIT_RATION

        # Sets the MongoDB database name to extract raw records from
        self.collection_name: str = training_pipeline.DATA_INGESTION_COLLECTION_NAME

        # Sets the MongoDB collection/table name
        self.database_name: str = training_pipeline.DATA_INGESTION_DATABASE_NAME

