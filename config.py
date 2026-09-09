import os
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

PGCONN_STRING = os.getenv("PGCONN_STRING")
PGCONN_MATRIKKEL = os.getenv("PGCONN_MATRIKKEL")


PGCONN_FLOMAKTSOMRADER = os.getenv("PGCONN_FLOMAKTSOMRADER_GIS")  
PGCONN_FLOMSONER       = os.getenv("PGCONN_FLOMSONER_GIS")        
PGCONN_BRANNSTASJONER  = os.getenv("PGCONN_BRANNSTASJONER_GIS")   

PGCONN_KVIKKLEIRE = os.getenv("PGCONN_KVIKKLEIRE_GIS")
PGCONN_SNOSKREDAKTSOMHETSKART = os.getenv("PGCONN_SNOSKREDAKTSOMHETSKART_GIS")
PGCONN_MATRIKKELENEIENDOMSKARTTEIG = os.getenv("PGCONN_MATRIKKELENEIENDOMSKARTTEIG_GIS")





PGCONN_AKTSOMHETSKART_JORD_FLOMSKRED = os.getenv("PGCONN_AKTSOMHETSKART_JORD_FLOMSKRED_GIS")

PGCONN_KOMMUNER = os.getenv("PGCONN_KOMMUNER_GIS")


PGCONN_FYLKER_GIS = os.getenv("PGCONN_FYLKER_GIS")
PGCONN_STATISTISKRUTENETT1KM_GIS = os.getenv("PGCONN_STATISTISKRUTENETT1KM_GIS")
PGCONN_TRAFIKKMENGDE_GIS = os.getenv("PGCONN_TRAFIKKMENGDE_GIS")
PGCONN_STEDSNAVN_GIS = os.getenv("PGCONN_STEDSNAVN_GIS")


PGCONN_AREALRESSURSKART_AR50 = os.getenv("PGCONN_AREALRESSURSKART_AR50")
PGCONN_STORMFLOHAVNIVA_GIS = os.getenv("PGCONN_STORMFLOHAVNIVA_GIS")



AZURE_OPENAI_KEY = os.getenv("AZURE_OPENAI_KEY")
AZURE_OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")

ORS_API_KEY = os.getenv("ORS_API_KEY", "")

AZURE_FOUNDRY_KEY = os.getenv("AZURE_FOUNDRY_KEY")
AZURE_FOUNDRY_ENDPOINT = os.getenv("AZURE_FOUNDRY_ENDPOINT")

# The nine open models were served locally with vLLM behind an
# OpenAI-compatible endpoint. Point this at your vLLM server; the API key is
# whatever the server expects (vLLM ignores it by default, so "EMPTY" is fine).
VLLM_ENDPOINT = os.getenv("VLLM_ENDPOINT", "http://localhost:8000/v1")
VLLM_API_KEY = os.getenv("VLLM_API_KEY", "EMPTY")



# model_id -> deployment / served-model name.
#
# The three managed models are Azure AI Foundry deployments. The nine open
# models were served with vLLM; the value here is the --served-model-name and
# the comment is the Hugging Face checkpoint (adjust both to match your own
# deployment — quantisation and revision affect results).
AZURE_MODEL_DEPLOYMENT = {
    # --- Azure AI Foundry (managed) ---
    "gpt-5-mini":              "gpt-5-mini",
    "DeepSeek-V3.2":           "DeepSeek-V3.2",
    "Mistral-Large-3":         "Mistral-Large-3",
    # --- vLLM (local, OpenAI-compatible) ---
    "gemma-4-31b-vllm":        "gemma-4-31b-vllm",        # google/gemma-4-31B-it
    "qwen2.5-32b-vllm":        "qwen2.5-32b-vllm",        # Qwen/Qwen2.5-32B-Instruct
    "mistral-small-24b-vllm":  "mistral-small-24b-vllm",  # mistralai/Mistral-Small-24B-Instruct-2501
    "qwen3-8b-vllm":           "qwen3-8b-vllm",           # Qwen/Qwen3-8B
    "qwen3-4b-vllm":           "qwen3-4b-vllm",           # Qwen/Qwen3-4B
    "qwen3-coder-30b-vllm":    "qwen3-coder-30b-vllm",    # Qwen/Qwen3-Coder-30B-A3B-Instruct
    "mistral-nemo-12b-vllm":   "mistral-nemo-12b-vllm",   # mistralai/Mistral-Nemo-Instruct-2407
    "gpt-oss-120b-vllm":       "gpt-oss-120b-vllm",       # openai/gpt-oss-120b
    "llama-3.3-70b-fp8-vllm":  "llama-3.3-70b-fp8-vllm",  # nvidia/Llama-3.3-70B-Instruct-FP8
}

# Reached through AzureChatOpenAI (azure_deployment). None of the paper's
# models are in this group; kept for completeness.
AZURE_OPENAI_MODEL_IDS: set[str] = set()

# Reached through a local vLLM server (ChatOpenAI with a custom base_url).
VLLM_MODEL_IDS = {
    "gemma-4-31b-vllm",
    "qwen2.5-32b-vllm",
    "mistral-small-24b-vllm",
    "qwen3-8b-vllm",
    "qwen3-4b-vllm",
    "qwen3-coder-30b-vllm",
    "mistral-nemo-12b-vllm",
    "gpt-oss-120b-vllm",
    "llama-3.3-70b-fp8-vllm",
}



AZURE_FOUNDRY_MODEL_IDS = (
    set(AZURE_MODEL_DEPLOYMENT.keys()) - AZURE_OPENAI_MODEL_IDS - VLLM_MODEL_IDS
)

# The 13 models evaluated in the paper.
ALL_MODELS = [
    "gemma-4-31b-vllm",
    "gpt-5-mini",
    "DeepSeek-V3.2",
    "qwen2.5-32b-vllm",
    "Mistral-Large-3",
    "mistral-small-24b-vllm",
    "qwen3-8b-vllm",
    "qwen3-4b-vllm",
    "qwen3-coder-30b-vllm",
    "gpt-oss-120b-vllm",
    "llama-3.3-70b-fp8-vllm",
    "mistral-nemo-12b-vllm",
    "functiongemma",
]











AZURE_OPENAI_EMBEDDING_DEPLOYMENT = os.getenv(
    "AZURE_OPENAI_EMBEDDING_DEPLOYMENT", "text-embedding-3-large"
)

EMBEDDINGS_TOP_K = int(os.getenv("EMBEDDINGS_TOP_K", "5"))





EMBEDDINGS_MIN_SCORE = float(os.getenv("EMBEDDINGS_MIN_SCORE", "0.20"))




EMBEDDINGS_TABLE_INDEX_PATH = os.getenv(
    "EMBEDDINGS_TABLE_INDEX_PATH",
    str(Path(__file__).resolve().parent / "backend" / "embeddings" / "table_index.json"),
)



OLLAMA_MODEL_IDS = {
    "functiongemma",
}





#blob storage


AZURE_STORAGE_CONNECTION_STRING = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
AZURE_STORAGE_CONTAINER = os.getenv("AZURE_STORAGE_CONTAINER", "llm-gis-evaluation-results")

STORAGE_VERSION = os.getenv("STORAGE_VERSION", "statistical_repeated_runs")


DB_DESCRIPTIONS = {
    "matrikkelenbygning": "Building and cadastral building data, including building identifiers, municipality attributes, status fields, and building representation points.",
    "flomaktsomrader": "Flood hazard and flood susceptibility spatial data, including hazard polygons and related flood-risk layers.",
    "flomsoner": "Flood zone spatial data, including flood hazard polygons and flood zone identifiers.",
    "kvikkleire": "Quick clay hazard data and related landslide-risk spatial layers.",
    "snoskredaktsomhetskart": "Snow avalanche susceptibility data and related hazard zones.",
    "matrikkeleneiendomskartteig": "Property parcel data with parcel identifiers, municipality attributes, parcel polygons, and cadastral parcel metadata.",
    "aktsomhetskart_jord_flomskred": "Soil and flood landslide susceptibility data and related hazard layers.",
    "kommuner": "Municipality boundary and municipality reference data, including official municipality names, municipality numbers, and municipality polygons.",
    "fylker": "County boundary and county reference data, including official county names, county numbers, and county polygons.",
    "statistiskrutenett1km": "Regular 1 km statistical grid for spatial aggregation and grid-based analysis independent of municipality boundaries.",
    "stedsnavn": "Place name data with coordinates, language form, municipality affiliation, and place name type.",

    
    "arealressurskart_ar50": "AR50 land resource data with area types, agriculture classes, and forest productivity information.",





}
