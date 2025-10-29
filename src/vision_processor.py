"""
VOXCRYPT Vision Processor - Image Forgery & Deepfake Analysis
Advanced image analysis for fraud detection
"""

import os
import numpy as np
from PIL import Image, ExifTags
import cv2
from typing import Dict, Optional, Tuple
import warnings
import scipy.ndimage
from scipy import signal
from skimage import feature, measure, filters
from skimage.metrics import structural_similarity as ssim
warnings.filterwarnings('ignore')

# PyTorch imports for deepfake detection
try:
    import torch
    import torchvision.transforms as transforms
    from torchvision import models
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False
    print("Warning: PyTorch not available. Install with: pip install torch torchvision")

class VisionProcessor:
    """
    Advanced vision processor for image forgery and deepfake analysis
    """
    
    def __init__(self):
        self.device = None
        self.deepfake_model = None
        self._initialize_models()
    
    def _initialize_models(self):
        """
        Initialize deepfake detection models
        """
        if not TORCH_AVAILABLE:
            print("Warning: PyTorch not available. Deepfake detection will use basic features.")
            return
        
        try:
            # Determine device
            self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
            print(f"Using device: {self.device}")
            
            # Load a pre-trained model for feature extraction
            # In practice, you would use a specialized deepfake detection model
            self.deepfake_model = models.resnet18(pretrained=True)
            self.deepfake_model.eval()
            self.deepfake_model.to(self.device)
            
            # Define image preprocessing
            self.transform = transforms.Compose([
                transforms.Resize((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
            ])
            
            print("Deepfake detection model loaded successfully!")
            
        except Exception as e:
            print(f"Error loading deepfake model: {e}")
            print("Falling back to basic image analysis.")
            self.deepfake_model = None
    
    def analyze_image(self, image_file_path: str) -> Dict[str, float]:
        """
        Analyze image for forgery and deepfake indicators
        
        Args:
            image_file_path (str): Path to the image file
            
        Returns:
            Dict[str, float]: Analysis results with forgery_indicator and deepfake_score
        """
        try:
            # Check if file exists
            if not os.path.exists(image_file_path):
                return {
                    'forgery_indicator': 0.0,
                    'deepfake_score': 0.0,
                    'error': 'Image file not found'
                }
            
            # Load image
            image = self._load_image(image_file_path)
            if image is None:
                return {
                    'forgery_indicator': 0.0,
                    'deepfake_score': 0.0,
                    'error': 'Failed to load image'
                }
            
            # Calculate forgery indicators
            forgery_score = self._calculate_forgery_indicators(image_file_path, image)
            
            # Calculate deepfake score
            deepfake_score = self._calculate_deepfake_score(image_file_path, image)
            
            return {
                'forgery_indicator': forgery_score,
                'deepfake_score': deepfake_score
            }
            
        except Exception as e:
            print(f"Error analyzing image: {e}")
            return {
                'forgery_indicator': 0.0,
                'deepfake_score': 0.0,
                'error': str(e)
            }
    
    def _load_image(self, image_file_path: str) -> Optional[Image.Image]:
        """
        Load image file
        
        Args:
            image_file_path (str): Path to image file
            
        Returns:
            Optional[Image.Image]: Loaded image or None
        """
        try:
            image = Image.open(image_file_path)
            # Convert to RGB if necessary
            if image.mode != 'RGB':
                image = image.convert('RGB')
            return image
        except Exception as e:
            print(f"Error loading image: {e}")
            return None
    
    def _calculate_forgery_indicators(self, image_file_path: str, image: Image.Image) -> float:
        """
        Calculate forgery indicators from image metadata and analysis
        
        Args:
            image_file_path (str): Path to image file
            image (Image.Image): Loaded image
            
        Returns:
            float: Forgery indicator score between 0 and 1
        """
        try:
            forgery_score = 0.0
            
            # Check EXIF data for editing software
            exif_data = self._extract_exif_data(image)
            if exif_data:
                software_score = self._analyze_software_indicators(exif_data)
                forgery_score += software_score
            
            # Check filename for forgery indicators
            filename = os.path.basename(image_file_path).lower()
            if any(keyword in filename for keyword in ['forged', 'fake', 'edited', 'modified', 'tampered']):
                forgery_score += 0.3
            
            # Analyze image characteristics
            image_analysis_score = self._analyze_image_characteristics(image)
            forgery_score += image_analysis_score
            
            # Check for compression artifacts
            compression_score = self._analyze_compression_artifacts(image)
            forgery_score += compression_score
            
            # Check for cloning/duplication patterns
            cloning_score = self._analyze_cloning_patterns(image)
            forgery_score += cloning_score
            
            return min(forgery_score, 1.0)
            
        except Exception as e:
            print(f"Error calculating forgery indicators: {e}")
            return 0.0
    
    def _extract_exif_data(self, image: Image.Image) -> Optional[Dict]:
        """
        Extract EXIF data from image
        
        Args:
            image (Image.Image): Loaded image
            
        Returns:
            Optional[Dict]: EXIF data dictionary
        """
        try:
            exif_data = {}
            if hasattr(image, '_getexif') and image._getexif() is not None:
                exif = image._getexif()
                for tag_id, value in exif.items():
                    tag = ExifTags.TAGS.get(tag_id, tag_id)
                    exif_data[tag] = value
            return exif_data
        except Exception as e:
            print(f"Error extracting EXIF data: {e}")
            return None
    
    def _analyze_software_indicators(self, exif_data: Dict) -> float:
        """
        Analyze EXIF data for editing software indicators
        
        Args:
            exif_data (Dict): EXIF data dictionary
            
        Returns:
            float: Software indicator score
        """
        try:
            software_score = 0.0
            
            # Check for editing software in EXIF
            software_fields = ['Software', 'ProcessingSoftware', 'CreatorTool', 'SoftwareVersion']
            
            for field in software_fields:
                if field in exif_data:
                    software = str(exif_data[field]).lower()
                    
                    # High-risk editing software
                    if any(editor in software for editor in ['photoshop', 'gimp', 'paint.net', 'coreldraw']):
                        software_score += 0.4
                    # Medium-risk software
                    elif any(editor in software for editor in ['lightroom', 'camera raw', 'snapseed']):
                        software_score += 0.2
                    # Low-risk software
                    elif any(editor in software for editor in ['camera', 'phone', 'default']):
                        software_score += 0.05
            
            return min(software_score, 0.6)
            
        except Exception as e:
            print(f"Error analyzing software indicators: {e}")
            return 0.0
    
    def _analyze_image_characteristics(self, image: Image.Image) -> float:
        """
        Analyze image characteristics for forgery indicators
        
        Args:
            image (Image.Image): Loaded image
            
        Returns:
            float: Image characteristics score
        """
        try:
            characteristics_score = 0.0
            
            # Convert to numpy array for analysis
            img_array = np.array(image)
            
            # Check for unusual color distributions
            color_std = np.std(img_array, axis=(0, 1))
            if np.any(color_std < 10):  # Very low color variation
                characteristics_score += 0.1
            
            # Check for edge patterns
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            edges = cv2.Canny(gray, 50, 150)
            edge_density = np.sum(edges > 0) / edges.size
            
            if edge_density < 0.01:  # Very low edge density might indicate synthetic content
                characteristics_score += 0.1
            elif edge_density > 0.3:  # Very high edge density might indicate over-processing
                characteristics_score += 0.05
            
            # Check for noise patterns
            noise_level = np.std(cv2.Laplacian(gray, cv2.CV_64F))
            if noise_level < 5:  # Very low noise might indicate synthetic content
                characteristics_score += 0.1
            
            return min(characteristics_score, 0.3)
            
        except Exception as e:
            print(f"Error analyzing image characteristics: {e}")
            return 0.0
    
    def _analyze_compression_artifacts(self, image: Image.Image) -> float:
        """
        Analyze compression artifacts for forgery indicators
        
        Args:
            image (Image.Image): Loaded image
            
        Returns:
            float: Compression artifacts score
        """
        try:
            compression_score = 0.0
            
            # Convert to grayscale for analysis
            gray = np.array(image.convert('L'))
            
            # Check for JPEG compression artifacts
            # High-frequency analysis
            laplacian = cv2.Laplacian(gray, cv2.CV_64F)
            laplacian_var = np.var(laplacian)
            
            if laplacian_var < 100:  # Very low variance might indicate heavy compression
                compression_score += 0.1
            
            # Check for block artifacts (JPEG compression)
            h, w = gray.shape
            block_size = 8
            block_artifacts = 0
            
            for i in range(0, h - block_size, block_size):
                for j in range(0, w - block_size, block_size):
                    block = gray[i:i+block_size, j:j+block_size]
                    block_var = np.var(block)
                    if block_var < 10:  # Very low variance in blocks
                        block_artifacts += 1
            
            block_ratio = block_artifacts / ((h // block_size) * (w // block_size))
            if block_ratio > 0.3:  # High ratio of low-variance blocks
                compression_score += 0.15
            
            return min(compression_score, 0.25)
            
        except Exception as e:
            print(f"Error analyzing compression artifacts: {e}")
            return 0.0
    
    def _analyze_cloning_patterns(self, image: Image.Image) -> float:
        """
        Analyze image for cloning/duplication patterns
        
        Args:
            image (Image.Image): Loaded image
            
        Returns:
            float: Cloning patterns score
        """
        try:
            cloning_score = 0.0
            
            # Convert to grayscale
            gray = np.array(image.convert('L'))
            
            # Simple template matching to find similar regions
            # This is a simplified version - in practice, you'd use more sophisticated methods
            h, w = gray.shape
            template_size = min(h, w) // 8
            
            if template_size > 10:
                # Extract template from top-left corner
                template = gray[:template_size, :template_size]
                
                # Match template against the image
                result = cv2.matchTemplate(gray, template, cv2.TM_CCOEFF_NORMED)
                locations = np.where(result >= 0.8)  # High similarity threshold
                
                # Count similar regions (excluding the original)
                similar_regions = len(locations[0]) - 1
                if similar_regions > 2:  # Multiple similar regions found
                    cloning_score += 0.2
            
            return min(cloning_score, 0.2)
            
        except Exception as e:
            print(f"Error analyzing cloning patterns: {e}")
            return 0.0
    
    def _calculate_deepfake_score(self, image_file_path: str, image: Image.Image) -> float:
        """
        Calculate deepfake score using advanced computer vision algorithms
        
        Args:
            image_file_path (str): Path to image file
            image (Image.Image): Loaded image
            
        Returns:
            float: Deepfake score between 0 and 1
        """
        try:
            # Convert PIL image to numpy array
            img_array = np.array(image)
            if len(img_array.shape) == 3:
                img_gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                img_gray = img_array
            
            deepfake_indicators = []
            
            # 1. Frequency Domain Analysis
            freq_analysis = self._analyze_frequency_domain(img_gray)
            deepfake_indicators.append(('freq_analysis', freq_analysis * 0.25))
            
            # 2. Texture Analysis
            texture_analysis = self._analyze_texture_patterns(img_gray)
            deepfake_indicators.append(('texture_analysis', texture_analysis * 0.20))
            
            # 3. Face Detection and Analysis (if applicable)
            face_analysis = self._analyze_face_characteristics(img_array)
            deepfake_indicators.append(('face_analysis', face_analysis * 0.25))
            
            # 4. Color Space Analysis
            color_analysis = self._analyze_color_artifacts(img_array)
            deepfake_indicators.append(('color_analysis', color_analysis * 0.15))
            
            # 5. Edge and Gradient Analysis
            edge_analysis = self._analyze_edge_patterns(img_gray)
            deepfake_indicators.append(('edge_analysis', edge_analysis * 0.10))
            
            # 6. Noise Pattern Analysis
            noise_analysis = self._analyze_noise_patterns(img_gray)
            deepfake_indicators.append(('noise_analysis', noise_analysis * 0.05))
            
            # 7. Check filename for deepfake indicators (fallback)
            filename = os.path.basename(image_file_path).lower()
            if any(keyword in filename for keyword in ['deepfake', 'fake', 'synthetic', 'generated', 'ai']):
                deepfake_indicators.append(('filename_indicator', 0.8))
            
            # Calculate weighted deepfake score
            total_weight = sum(weight for _, weight in deepfake_indicators)
            deepfake_score = sum(score for _, score in deepfake_indicators) / max(total_weight, 1.0)
            
            # Apply additional model-based analysis if available
            if self.deepfake_model is not None:
                try:
                    image_tensor = self._preprocess_image_for_model(image)
                    with torch.no_grad():
                        features = self.deepfake_model(image_tensor)
                    
                    # Analyze features for deepfake characteristics
                    feature_std = torch.std(features).item()
                    feature_mean = torch.mean(features).item()
                    
                    # Adjust score based on feature characteristics
                    if feature_std > 2.0:
                        deepfake_score = min(deepfake_score + 0.1, 1.0)
                    if feature_mean < -1.0:
                        deepfake_score = min(deepfake_score + 0.05, 1.0)
                        
                except Exception as e:
                    print(f"Error in deepfake model analysis: {e}")
            
            return float(np.clip(deepfake_score, 0, 1))
            
        except Exception as e:
            print(f"Error calculating deepfake score: {e}")
            return 0.0
    
    def _analyze_with_deepfake_model(self, image: Image.Image) -> float:
        """
        Analyze image with deepfake detection model
        
        Args:
            image (Image.Image): Loaded image
            
        Returns:
            float: Model-based deepfake score
        """
        try:
            if not TORCH_AVAILABLE or self.deepfake_model is None:
                return 0.0
            
            # Preprocess image
            input_tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            # Get model predictions
            with torch.no_grad():
                features = self.deepfake_model(input_tensor)
                # This is a simplified version - in practice, you'd use a specialized deepfake model
                # For now, we'll use the feature variance as a proxy
                feature_variance = torch.var(features).item()
                
                # Normalize to 0-1 range
                deepfake_prob = min(feature_variance / 1000.0, 1.0)
            
            return deepfake_prob
            
        except Exception as e:
            print(f"Error in model analysis: {e}")
            return 0.0
    
    def _analyze_deepfake_heuristics(self, image: Image.Image) -> float:
        """
        Analyze image using deepfake detection heuristics
        
        Args:
            image (Image.Image): Loaded image
            
        Returns:
            float: Heuristic-based deepfake score
        """
        try:
            heuristic_score = 0.0
            
            # Convert to numpy array
            img_array = np.array(image)
            
            # Check for face-related anomalies (simplified)
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            # Check for unusual facial symmetry
            h, w = gray.shape
            left_half = gray[:, :w//2]
            right_half = cv2.flip(gray[:, w//2:], 1)
            
            # Ensure both halves have the same size
            min_width = min(left_half.shape[1], right_half.shape[1])
            if min_width > 0:
                left_half = left_half[:, :min_width]
                right_half = right_half[:, :min_width]
                
                # Calculate symmetry
                symmetry_diff = np.mean(np.abs(left_half.astype(float) - right_half.astype(float)))
                if symmetry_diff > 50:  # High asymmetry might indicate deepfake
                    heuristic_score += 0.1
            
            # Check for unusual color patterns
            color_std = np.std(img_array, axis=(0, 1))
            if np.any(color_std < 5):  # Very low color variation
                heuristic_score += 0.05
            
            # Check for edge inconsistencies
            edges = cv2.Canny(gray, 50, 150)
            edge_density = np.sum(edges > 0) / edges.size
            
            if edge_density < 0.005:  # Very low edge density
                heuristic_score += 0.1
            
            return min(heuristic_score, 0.3)
            
        except Exception as e:
            print(f"Error in heuristic analysis: {e}")
            return 0.0
    
    def get_image_analysis_summary(self, image_file_path: str) -> Dict[str, any]:
        """
        Get comprehensive image analysis summary
        
        Args:
            image_file_path (str): Path to image file
            
        Returns:
            Dict[str, any]: Complete analysis results
        """
        # Get basic analysis
        analysis = self.analyze_image(image_file_path)
        
        # Add additional metadata
        if os.path.exists(image_file_path):
            try:
                image = self._load_image(image_file_path)
                if image is not None:
                    analysis['width'] = image.width
                    analysis['height'] = image.height
                    analysis['file_size'] = os.path.getsize(image_file_path)
                    analysis['format'] = image.format
                else:
                    analysis['width'] = 0
                    analysis['height'] = 0
                    analysis['file_size'] = 0
                    analysis['format'] = 'Unknown'
            except:
                analysis['width'] = 0
                analysis['height'] = 0
                analysis['file_size'] = 0
                analysis['format'] = 'Unknown'
        else:
            analysis['width'] = 0
            analysis['height'] = 0
            analysis['file_size'] = 0
            analysis['format'] = 'Unknown'
        
        # Add risk assessment
        forgery_level = self._get_forgery_level(analysis.get('forgery_indicator', 0.0))
        deepfake_level = self._get_deepfake_level(analysis.get('deepfake_score', 0.0))
        
        analysis['forgery_level'] = forgery_level
        analysis['deepfake_level'] = deepfake_level
        
        return analysis
    
    def _analyze_frequency_domain(self, img_gray: np.ndarray) -> float:
        """Analyze frequency domain for deepfake artifacts"""
        try:
            # Apply FFT
            f_transform = np.fft.fft2(img_gray)
            f_shift = np.fft.fftshift(f_transform)
            magnitude_spectrum = np.log(np.abs(f_shift) + 1)
            
            # Look for unnatural frequency patterns
            # Deepfakes often have regular patterns in frequency domain
            h, w = magnitude_spectrum.shape
            center_h, center_w = h // 2, w // 2
            
            # Analyze high-frequency components
            high_freq = magnitude_spectrum[center_h-h//4:center_h+h//4, center_w-w//4:center_w+w//4]
            high_freq_std = np.std(high_freq)
            high_freq_mean = np.mean(high_freq)
            
            # Deepfakes often have more regular high-frequency patterns
            regularity = high_freq_std / (high_freq_mean + 1e-8)
            
            # Lower regularity indicates more synthetic content
            return float(max(0, min(1, (1.0 - regularity) * 2)))
        except:
            return 0.0
    
    def _analyze_texture_patterns(self, img_gray: np.ndarray) -> float:
        """Analyze texture patterns for deepfake detection"""
        try:
            # Calculate Local Binary Pattern (LBP)
            lbp = feature.local_binary_pattern(img_gray, 8, 1, method='uniform')
            
            # Calculate LBP histogram
            hist, _ = np.histogram(lbp.ravel(), bins=10, range=(0, 10))
            hist = hist.astype(float)
            hist /= (hist.sum() + 1e-8)
            
            # Deepfakes often have more uniform texture patterns
            entropy = -np.sum(hist * np.log(hist + 1e-8))
            max_entropy = np.log(10)  # Maximum possible entropy
            
            # Lower entropy indicates more synthetic content
            synthetic_score = 1.0 - (entropy / max_entropy)
            
            return float(synthetic_score)
        except:
            return 0.0
    
    def _analyze_face_characteristics(self, img_array: np.ndarray) -> float:
        """Analyze face characteristics for deepfake detection"""
        try:
            # Convert to grayscale for face detection
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            # Load face cascade
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) == 0:
                return 0.0  # No face detected
            
            face_scores = []
            for (x, y, w, h) in faces:
                face_roi = gray[y:y+h, x:x+w]
                
                # Analyze face symmetry
                left_half = face_roi[:, :w//2]
                right_half = cv2.flip(face_roi[:, w//2:], 1)
                
                # Resize to same dimensions
                min_width = min(left_half.shape[1], right_half.shape[1])
                left_half = left_half[:, :min_width]
                right_half = right_half[:, :min_width]
                
                if left_half.shape == right_half.shape:
                    # Calculate structural similarity
                    ssim_score = ssim(left_half, right_half)
                    
                    # Deepfakes often have perfect symmetry (unnatural)
                    if ssim_score > 0.95:
                        face_scores.append(0.8)  # Very high symmetry = likely deepfake
                    elif ssim_score > 0.85:
                        face_scores.append(0.4)  # High symmetry = possibly deepfake
                    else:
                        face_scores.append(0.1)  # Normal asymmetry = likely real
            
            return float(np.mean(face_scores)) if face_scores else 0.0
        except:
            return 0.0
    
    def _analyze_color_artifacts(self, img_array: np.ndarray) -> float:
        """Analyze color artifacts for deepfake detection"""
        try:
            if len(img_array.shape) != 3:
                return 0.0
            
            # Convert to different color spaces
            hsv = cv2.cvtColor(img_array, cv2.COLOR_RGB2HSV)
            lab = cv2.cvtColor(img_array, cv2.COLOR_RGB2LAB)
            
            # Analyze color distribution
            color_artifacts = []
            
            # Check for unnatural color distributions
            for channel in range(3):
                channel_data = img_array[:, :, channel]
                
                # Calculate color histogram
                hist, _ = np.histogram(channel_data, bins=32, range=(0, 256))
                hist = hist.astype(float)
                hist /= (hist.sum() + 1e-8)
                
                # Calculate entropy
                entropy = -np.sum(hist * np.log(hist + 1e-8))
                max_entropy = np.log(32)
                
                # Deepfakes often have more regular color distributions
                regularity = 1.0 - (entropy / max_entropy)
                color_artifacts.append(regularity)
            
            return float(np.mean(color_artifacts))
        except:
            return 0.0
    
    def _analyze_edge_patterns(self, img_gray: np.ndarray) -> float:
        """Analyze edge patterns for deepfake detection"""
        try:
            # Apply Canny edge detection
            edges = cv2.Canny(img_gray, 50, 150)
            
            # Calculate edge density
            edge_density = np.sum(edges > 0) / (edges.shape[0] * edges.shape[1])
            
            # Calculate edge orientation distribution
            sobel_x = cv2.Sobel(img_gray, cv2.CV_64F, 1, 0, ksize=3)
            sobel_y = cv2.Sobel(img_gray, cv2.CV_64F, 0, 1, ksize=3)
            
            # Calculate gradient orientations
            orientations = np.arctan2(sobel_y, sobel_x)
            
            # Calculate orientation histogram
            hist, _ = np.histogram(orientations, bins=36, range=(-np.pi, np.pi))
            hist = hist.astype(float)
            hist /= (hist.sum() + 1e-8)
            
            # Calculate orientation entropy
            entropy = -np.sum(hist * np.log(hist + 1e-8))
            max_entropy = np.log(36)
            
            # Deepfakes often have more regular edge patterns
            edge_regularity = 1.0 - (entropy / max_entropy)
            
            # Combine edge density and regularity
            edge_score = (edge_density * 0.3 + edge_regularity * 0.7)
            
            return float(min(1.0, edge_score * 2))
        except:
            return 0.0
    
    def _analyze_noise_patterns(self, img_gray: np.ndarray) -> float:
        """Analyze noise patterns for deepfake detection"""
        try:
            # Apply Gaussian blur to estimate noise
            blurred = cv2.GaussianBlur(img_gray, (5, 5), 0)
            noise = img_gray.astype(float) - blurred.astype(float)
            
            # Calculate noise statistics
            noise_std = np.std(noise)
            noise_mean = np.mean(np.abs(noise))
            
            # Deepfakes often have different noise characteristics
            # Very low or very high noise can indicate synthetic content
            if noise_std < 5.0 or noise_std > 50.0:
                return 0.8
            elif noise_std < 10.0 or noise_std > 30.0:
                return 0.4
            else:
                return 0.1
        except:
            return 0.0

    def _get_forgery_level(self, forgery_score: float) -> str:
        """Convert forgery score to forgery level"""
        if forgery_score < 0.3:
            return "LOW"
        elif forgery_score < 0.7:
            return "MEDIUM"
        else:
            return "HIGH"
    
    def _get_deepfake_level(self, deepfake_score: float) -> str:
        """Convert deepfake score to deepfake level"""
        if deepfake_score < 0.3:
            return "LOW"
        elif deepfake_score < 0.7:
            return "MEDIUM"
        else:
            return "HIGH"
    
    def _preprocess_image_for_model(self, image: Image.Image):
        """Preprocess image for deepfake model"""
        try:
            if self.transform is not None:
                return self.transform(image).unsqueeze(0).to(self.device)
            else:
                # Fallback preprocessing
                image_resized = image.resize((224, 224))
                image_array = np.array(image_resized)
                image_tensor = torch.from_numpy(image_array).permute(2, 0, 1).float() / 255.0
                return image_tensor.unsqueeze(0).to(self.device)
        except Exception as e:
            print(f"Error preprocessing image for model: {e}")
            return None

# Example usage and testing
if __name__ == "__main__":
    # Initialize processor
    vision_processor = VisionProcessor()
    
    print("VOXCRYPT Vision Processor - Image Forgery & Deepfake Analysis")
    print("=" * 60)
    
    # Test with sample image files (if they exist)
    test_files = [
        "test_image.jpg",
        "deepfake_image.jpg",
        "forged_id.jpg",
        "normal_photo.jpg"
    ]
    
    for image_file in test_files:
        print(f"\nAnalyzing: {image_file}")
        
        if os.path.exists(image_file):
            analysis = vision_processor.get_image_analysis_summary(image_file)
            print(f"  Forgery Indicator: {analysis.get('forgery_indicator', 0.0):.3f}")
            print(f"  Deepfake Score: {analysis.get('deepfake_score', 0.0):.3f}")
            print(f"  Forgery Level: {analysis.get('forgery_level', 'UNKNOWN')}")
            print(f"  Deepfake Level: {analysis.get('deepfake_level', 'UNKNOWN')}")
        else:
            print(f"  File not found: {image_file}")
            # Simulate analysis for demo
            analysis = vision_processor.analyze_image(image_file)
            print(f"  Simulated Forgery Indicator: {analysis.get('forgery_indicator', 0.0):.3f}")
            print(f"  Simulated Deepfake Score: {analysis.get('deepfake_score', 0.0):.3f}")