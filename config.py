import os

from dotenv import load_dotenv

# Load environmental parameters from the local.env configuration file
load_dotenv()

class SystemConfig:
    """
    Centralized configuration class defining system-wide constants, database URIs, 
    API keys, and workflow execution limits.
    """
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    
    # Milvus connection parameters defaults
    MILVUS_URI = os.environ.get("MILVUS_URI", "http://localhost:19530")
    MILVUS_TOKEN = os.environ.get("MILVUS_TOKEN", "root:Milvus")
    
    # Database indexing and schema parameters
    COLLECTION_NAME = "clinical_trials_hybrid_v1"
    
    # HuggingFace Pre-trained Model identification
    EMBEDDING_MODEL_NAME = "emilyalsentzer/Bio_ClinicalBERT"
    VECTOR_DIMENSION = 768
    
    # Agentic Workflow Parameters
    MAX_RETRIEVAL_RETRIES = 3
    BATCH_PROCESSING_SIZE = 32

# Instantiate singleton configuration object
config = SystemConfig()config = SystemConfig()