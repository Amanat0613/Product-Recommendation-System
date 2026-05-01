import torch
from transformers import CLIPProcessor, CLIPModel
from PIL import Image
import numpy as np
import io
from ..config import settings

class VisualSearchService:
    def __init__(self):
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = CLIPModel.from_pretrained(settings.CLIP_MODEL_NAME).to(self.device)
        self.processor = CLIPProcessor.from_pretrained(settings.CLIP_MODEL_NAME)
        self.embeddings_cache = {}

    def generate_embedding(self, image_content: bytes):
        image = Image.open(io.BytesIO(image_content)).convert("RGB")
        image = image.resize((224, 224))
        
        inputs = self.processor(images=image, return_tensors="pt").to(self.device)
        with torch.no_grad():
            image_features = self.model.get_image_features(**inputs)
        
        # Handle cases where image_features might be a BaseModelOutput object
        if not isinstance(image_features, torch.Tensor):
            if hasattr(image_features, "image_embeds"):
                image_features = image_features.image_embeds
            elif hasattr(image_features, "pooler_output"):
                image_features = image_features.pooler_output
        
        # Normalize and convert to list
        embedding = image_features.cpu().numpy().flatten().tolist()
        return embedding

    @staticmethod
    def cosine_similarity(a, b):
        if a is None or b is None:
            return 0.0
        try:
            a = np.array(a, dtype=np.float32)
            b = np.array(b, dtype=np.float32)
            
            # Check for zero vectors to avoid division by zero
            norm_a = np.linalg.norm(a)
            norm_b = np.linalg.norm(b)
            
            if norm_a == 0 or norm_b == 0:
                return 0.0
                
            return float(np.dot(a, b) / (norm_a * norm_b))
        except Exception as e:
            print(f"Error calculating similarity: {e}")
            return 0.0

visual_service = VisualSearchService()
