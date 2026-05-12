import json
import random
import uuid
from datetime import datetime, timedelta
from models import db, Creator, Model, Collection, Prediction, Version, collection_models


def generate_id():
    return uuid.uuid4().hex[:12]


def seed_database():
    """Seed the database with realistic mock data."""

    # ── Creators ──────────────────────────────────────────────
    creators_data = [
        {
            'username': 'black-forest-labs',
            'display_name': 'Black Forest Labs',
            'bio': 'Creators of FLUX, advancing state-of-the-art generative deep learning models for media.',
            'github_url': 'https://github.com/black-forest-labs',
            'is_official': True,
        },
        {
            'username': 'stability-ai',
            'display_name': 'Stability AI',
            'bio': 'Building open AI tools that let people everywhere tap into their creativity.',
            'github_url': 'https://github.com/Stability-AI',
            'is_official': True,
        },
        {
            'username': 'meta',
            'display_name': 'Meta',
            'bio': 'Building the future of human connection and the technology that makes it possible.',
            'github_url': 'https://github.com/facebookresearch',
            'is_official': True,
        },
        {
            'username': 'openai',
            'display_name': 'OpenAI',
            'bio': 'Creating safe and beneficial AI.',
            'github_url': 'https://github.com/openai',
            'is_official': True,
        },
        {
            'username': 'mistralai',
            'display_name': 'Mistral AI',
            'bio': 'Open and portable generative AI for devs and businesses.',
            'github_url': 'https://github.com/mistralai',
            'is_official': True,
        },
        {
            'username': 'lucataco',
            'display_name': 'lucataco',
            'bio': 'Community contributor building and deploying AI models.',
            'github_url': 'https://github.com/lucataco',
            'is_official': False,
        },
        {
            'username': 'cjwbw',
            'display_name': 'chenxwh',
            'bio': 'ML researcher and open source contributor.',
            'github_url': 'https://github.com/chenxwh',
            'is_official': False,
        },
        {
            'username': 'sczhou',
            'display_name': 'Shangchen Zhou',
            'bio': 'Research scientist focused on computer vision and image restoration.',
            'github_url': 'https://github.com/sczhou',
            'is_official': False,
        },
    ]

    creators = {}
    for cd in creators_data:
        c = Creator(**cd)
        db.session.add(c)
        db.session.flush()
        creators[cd['username']] = c

    # ── Models ────────────────────────────────────────────────
    models_data = [
        # Text-to-Image
        {
            'name': 'FLUX.1 [dev]',
            'slug': 'flux-dev',
            'description': 'A 12 billion parameter rectified flow transformer capable of generating images from text descriptions.',
            'creator_username': 'black-forest-labs',
            'category': 'text-to-image',
            'run_count': 70_100_000,
            'price_text': '$0.03 per image',
            'price_per_unit': 0.03,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia H100 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt for image generation', 'default': ''},
                'aspect_ratio': {'type': 'string', 'description': 'Aspect ratio for the generated image', 'default': '1:1', 'enum': ['1:1', '16:9', '9:16', '4:3', '3:4']},
                'num_outputs': {'type': 'integer', 'description': 'Number of outputs', 'default': 1, 'min': 1, 'max': 4},
                'guidance': {'type': 'number', 'description': 'Guidance scale for generation', 'default': 3.5, 'min': 0, 'max': 10},
                'num_inference_steps': {'type': 'integer', 'description': 'Number of denoising steps', 'default': 28, 'min': 1, 'max': 50},
                'output_format': {'type': 'string', 'description': 'Format of the output image', 'default': 'webp', 'enum': ['webp', 'png', 'jpg']},
                'output_quality': {'type': 'integer', 'description': 'Quality of the output image (0-100)', 'default': 80, 'min': 0, 'max': 100},
            }),
            'readme': '# FLUX.1 [dev]\n\nFLUX.1 [dev] is a 12 billion parameter rectified flow transformer capable of generating images from text descriptions. It is the guidance-distilled variant of FLUX.1, optimized for efficiency.\n\n## Features\n- High quality text-to-image generation\n- Fast inference with guidance distillation\n- Support for various aspect ratios\n- Commercial use allowed\n\n## Usage\nProvide a text prompt and optional parameters to generate images.\n\n## License\nFLUX.1 [dev] is released under the FLUX.1-dev Non-Commercial License.',
        },
        {
            'name': 'FLUX.2 [pro]',
            'slug': 'flux-2-pro',
            'description': 'State-of-the-art image generation with highest quality, prompt following, and visual appeal.',
            'creator_username': 'black-forest-labs',
            'category': 'text-to-image',
            'run_count': 15_200_000,
            'price_text': '$0.05 per image',
            'price_per_unit': 0.05,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia H100 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt for image generation', 'default': ''},
                'aspect_ratio': {'type': 'string', 'description': 'Aspect ratio', 'default': '1:1', 'enum': ['1:1', '16:9', '9:16', '4:3', '3:4', '21:9']},
                'steps': {'type': 'integer', 'description': 'Number of inference steps', 'default': 25, 'min': 1, 'max': 50},
                'guidance': {'type': 'number', 'description': 'Guidance scale', 'default': 3.0, 'min': 1.5, 'max': 5.0},
                'safety_tolerance': {'type': 'integer', 'description': 'Safety tolerance (1-5)', 'default': 2, 'min': 1, 'max': 5},
                'output_format': {'type': 'string', 'description': 'Output format', 'default': 'webp', 'enum': ['webp', 'png', 'jpg']},
            }),
            'readme': '# FLUX.2 [pro]\n\nThe latest flagship model from Black Forest Labs, offering the highest quality image generation with unmatched prompt adherence.\n\n## Features\n- State-of-the-art text-to-image generation\n- Superior prompt following and text rendering\n- Highest visual quality and aesthetic appeal\n- Support for multiple aspect ratios and output formats\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "black-forest-labs/flux-2-pro",\n    input={"prompt": "a beautiful sunset over mountains"}\n)\nprint(output)\n```\n\n## API\n\nProvide a text prompt and optional parameters like aspect ratio, guidance scale, and safety tolerance. The model returns a generated image URL.\n\n## Notes\n- Best used for high-quality commercial image generation\n- Supports output formats: webp, png, jpg\n- Safety tolerance can be adjusted from 1 (strict) to 5 (permissive)',
        },
        {
            'name': 'FLUX.1 [schnell]',
            'slug': 'flux-schnell',
            'description': 'The fastest image generation model tailored for local development and personal use.',
            'creator_username': 'black-forest-labs',
            'category': 'text-to-image',
            'run_count': 259_000,
            'price_text': '$0.003 per image',
            'price_per_unit': 0.003,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia H100 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt', 'default': ''},
                'num_outputs': {'type': 'integer', 'description': 'Number of images', 'default': 1, 'min': 1, 'max': 4},
                'aspect_ratio': {'type': 'string', 'description': 'Aspect ratio', 'default': '1:1', 'enum': ['1:1', '16:9', '9:16']},
                'output_format': {'type': 'string', 'description': 'Output format', 'default': 'webp', 'enum': ['webp', 'png', 'jpg']},
            }),
            'readme': '# FLUX.1 [schnell]\n\nThe fastest model in the FLUX family, optimized for speed and local development. Ideal for rapid prototyping and personal use.\n\n## Features\n- Extremely fast inference (4 steps)\n- Optimized for local and edge deployment\n- Low cost per image\n- Apache 2.0 license for open use\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "black-forest-labs/flux-schnell",\n    input={"prompt": "a mountain lake at dawn"}\n)\nprint(output)\n```\n\n## API\n\nAccepts a text prompt, number of outputs (1-4), aspect ratio, and output format. Returns generated image URLs.\n\n## Performance\n- Generates images in under 1 second on H100 GPUs\n- Best suited for development and testing workflows\n- Trade-off: slightly lower quality than dev/pro variants for much faster speed',
        },
        {
            'name': 'Stable Diffusion XL',
            'slug': 'sdxl',
            'description': 'A text-to-image generative AI model that creates beautiful images.',
            'creator_username': 'stability-ai',
            'category': 'text-to-image',
            'run_count': 45_000_000,
            'price_text': '$0.04 per image',
            'price_per_unit': 0.04,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Input prompt', 'default': ''},
                'negative_prompt': {'type': 'string', 'description': 'Negative prompt', 'default': ''},
                'width': {'type': 'integer', 'description': 'Width', 'default': 1024, 'min': 512, 'max': 2048},
                'height': {'type': 'integer', 'description': 'Height', 'default': 1024, 'min': 512, 'max': 2048},
                'num_inference_steps': {'type': 'integer', 'description': 'Steps', 'default': 25, 'min': 1, 'max': 50},
                'guidance_scale': {'type': 'number', 'description': 'Guidance scale', 'default': 7.5, 'min': 1, 'max': 20},
                'scheduler': {'type': 'string', 'description': 'Scheduler', 'default': 'K_EULER', 'enum': ['DDIM', 'K_EULER', 'DPMSolverMultistep', 'HeunDiscrete']},
            }),
            'readme': '# Stable Diffusion XL\n\nSDXL is a latent text-to-image diffusion model capable of generating photo-realistic images from text descriptions. It represents a significant leap in image quality over previous Stable Diffusion versions.\n\n## Features\n- 1024x1024 base resolution\n- Enhanced text rendering and composition\n- Negative prompt support for fine-grained control\n- Multiple scheduler options (DDIM, K_EULER, DPMSolver, Heun)\n- Widely supported with extensive community fine-tunes and LoRAs\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "stability-ai/sdxl",\n    input={\n        "prompt": "a photo of an astronaut riding a horse",\n        "negative_prompt": "blurry, low quality",\n        "width": 1024,\n        "height": 1024\n    }\n)\nprint(output)\n```\n\n## API\n\nInput parameters include prompt, negative prompt, width, height, number of inference steps, guidance scale, and scheduler selection.\n\n## Notes\n- Released under the Stability AI Community License\n- Supports custom LoRA weights for specialized styles\n- Works well with ControlNet for guided generation',
        },
        {
            'name': 'Stable Diffusion 3.5 Large',
            'slug': 'stable-diffusion-3.5-large',
            'description': 'A large-scale text-to-image model with enhanced performance and quality.',
            'creator_username': 'stability-ai',
            'category': 'text-to-image',
            'run_count': 2_300_000,
            'price_text': '$0.065 per image',
            'price_per_unit': 0.065,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt', 'default': ''},
                'negative_prompt': {'type': 'string', 'description': 'Negative prompt', 'default': ''},
                'aspect_ratio': {'type': 'string', 'description': 'Aspect ratio', 'default': '1:1', 'enum': ['1:1', '16:9', '9:16', '4:5', '5:4']},
                'cfg_scale': {'type': 'number', 'description': 'CFG scale', 'default': 5.0, 'min': 1, 'max': 15},
                'steps': {'type': 'integer', 'description': 'Number of steps', 'default': 40, 'min': 1, 'max': 50},
            }),
            'readme': '# Stable Diffusion 3.5 Large\n\nThe latest iteration of Stable Diffusion with improved quality, better prompt adherence, and enhanced capabilities for complex compositions.\n\n## Features\n- Improved text-to-image quality over SDXL\n- Better understanding of complex multi-subject prompts\n- Enhanced text rendering within images\n- Multiple aspect ratio support\n- Configurable CFG scale for balancing creativity and adherence\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "stability-ai/stable-diffusion-3.5-large",\n    input={\n        "prompt": "a detailed illustration of a robot garden",\n        "aspect_ratio": "16:9",\n        "steps": 40\n    }\n)\nprint(output)\n```\n\n## API\n\nParameters include prompt, negative prompt, aspect ratio, CFG scale (1-15), and number of steps.\n\n## Notes\n- Uses the MMDiT architecture for improved generation\n- Supports aspect ratios: 1:1, 16:9, 9:16, 4:5, 5:4\n- Higher step counts produce more refined results',
        },
        # Image-to-Image / Image processing
        {
            'name': 'Real-ESRGAN',
            'slug': 'real-esrgan',
            'description': 'Real-ESRGAN with optional face correction and adjustable upscale.',
            'creator_username': 'cjwbw',
            'category': 'image-to-image',
            'run_count': 8_500_000,
            'price_text': '$0.02 per image',
            'price_per_unit': 0.02,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia T4 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Input image URL', 'format': 'uri'},
                'scale': {'type': 'number', 'description': 'Upscale factor', 'default': 4, 'min': 2, 'max': 10},
                'face_enhance': {'type': 'boolean', 'description': 'Enable face enhancement', 'default': False},
            }),
            'readme': '# Real-ESRGAN\n\nPractical image restoration model for general image and video upscaling. Supports optional face enhancement for portrait photos.\n\n## Features\n- General-purpose image upscaling (2x to 10x)\n- Optional GFPGAN face enhancement\n- Works on photos, illustrations, and AI-generated images\n- Handles both real-world degradation and compression artifacts\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "cjwbw/real-esrgan",\n    input={\n        "image": "https://example.com/low-res-photo.jpg",\n        "scale": 4,\n        "face_enhance": True\n    }\n)\nprint(output)\n```\n\n## API\n\nProvide an image URL, upscale factor (2-10), and optionally enable face enhancement. Returns the upscaled image URL.\n\n## Notes\n- Face enhancement uses GFPGAN under the hood\n- Best results with scale factors of 2x or 4x\n- Processing time increases with higher scale factors and larger input images',
        },
        {
            'name': 'CodeFormer',
            'slug': 'codeformer',
            'description': 'Robust face restoration algorithm for old photos or AI-generated faces.',
            'creator_username': 'sczhou',
            'category': 'image-to-image',
            'run_count': 5_200_000,
            'price_text': '$0.02 per image',
            'price_per_unit': 0.02,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia T4 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Input image', 'format': 'uri'},
                'codeformer_fidelity': {'type': 'number', 'description': 'Balance between quality and fidelity (0-1)', 'default': 0.7, 'min': 0, 'max': 1},
                'upscale': {'type': 'integer', 'description': 'Upscale factor', 'default': 2, 'min': 1, 'max': 4},
                'background_enhance': {'type': 'boolean', 'description': 'Enhance background', 'default': True},
                'face_upsample': {'type': 'boolean', 'description': 'Upsample restored faces', 'default': True},
            }),
            'readme': '# CodeFormer\n\nA robust face restoration algorithm designed for old photos, AI-generated faces, and degraded portrait images. Uses a learned codebook for high-quality face reconstruction.\n\n## Features\n- High-quality face restoration from degraded inputs\n- Adjustable fidelity-quality trade-off\n- Background enhancement option\n- Face upsampling for higher resolution output\n- Works on both real photos and AI-generated faces\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "sczhou/codeformer",\n    input={\n        "image": "https://example.com/old-photo.jpg",\n        "codeformer_fidelity": 0.7,\n        "upscale": 2,\n        "background_enhance": True\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts an image URL, fidelity parameter (0-1, where 0 prioritizes quality and 1 prioritizes fidelity to input), upscale factor, and background/face enhancement toggles.\n\n## Notes\n- Lower fidelity values produce higher quality but may change facial features\n- Combine with background_enhance for full-image restoration\n- Upscale supports 1x to 4x magnification',
        },
        {
            'name': 'Remove Background',
            'slug': 'remove-bg',
            'description': 'Remove images background.',
            'creator_username': 'lucataco',
            'category': 'image-to-image',
            'run_count': 12_000_000,
            'price_text': '$0.01 per image',
            'price_per_unit': 0.01,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia T4 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Input image', 'format': 'uri'},
            }),
            'readme': '# Remove Background\n\nRemove the background from any image quickly and accurately using deep learning segmentation.\n\n## Features\n- Fast and accurate background removal\n- Works on people, products, animals, and objects\n- Clean edge detection and alpha matting\n- No configuration needed - just provide an image\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "lucataco/remove-bg",\n    input={"image": "https://example.com/product-photo.jpg"}\n)\nprint(output)\n```\n\n## API\n\nSimply provide an image URL. The model returns a PNG image with a transparent background.\n\n## Notes\n- Ideal for e-commerce product photos\n- Output is always PNG format to preserve transparency\n- Works best with clear foreground subjects',
        },
        {
            'name': 'InstantID',
            'slug': 'instantid',
            'description': 'Make realistic images of real people instantly. Zero-shot identity-preserving generation.',
            'creator_username': 'lucataco',
            'category': 'image-to-image',
            'run_count': 3_100_000,
            'price_text': '$0.05 per image',
            'price_per_unit': 0.05,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Reference face image', 'format': 'uri'},
                'prompt': {'type': 'string', 'description': 'Text prompt', 'default': ''},
                'negative_prompt': {'type': 'string', 'description': 'Negative prompt', 'default': ''},
                'ip_adapter_scale': {'type': 'number', 'description': 'IP adapter scale', 'default': 0.8, 'min': 0, 'max': 1.5},
                'num_inference_steps': {'type': 'integer', 'description': 'Steps', 'default': 30, 'min': 1, 'max': 50},
            }),
            'readme': '# InstantID\n\nZero-shot identity-preserving image generation. Create realistic images of real people in any style or scenario while maintaining their facial identity.\n\n## Features\n- Zero-shot face transfer (no fine-tuning needed)\n- Identity preservation with a single reference image\n- Works with any text prompt for styling\n- Adjustable IP adapter scale for identity strength\n- Fast inference in seconds\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "lucataco/instantid",\n    input={\n        "image": "https://example.com/face-reference.jpg",\n        "prompt": "A portrait in the style of Van Gogh",\n        "ip_adapter_scale": 0.8\n    }\n)\nprint(output)\n```\n\n## API\n\nRequires a reference face image and a text prompt. Optional parameters include negative prompt, IP adapter scale (0-1.5), and inference steps.\n\n## Notes\n- Higher ip_adapter_scale values preserve more identity but reduce style flexibility\n- Best results with clear, front-facing reference photos\n- Supports negative prompts for excluding unwanted elements',
        },
        # Text-to-Text / LLMs
        {
            'name': 'LLaMA 3.1 70B',
            'slug': 'llama-3.1-70b',
            'description': 'Meta Llama 3.1 70B is a highly capable open-source LLM that can be used for a variety of tasks.',
            'creator_username': 'meta',
            'category': 'text-to-text',
            'run_count': 22_000_000,
            'price_text': '$0.65/M input tokens',
            'price_per_unit': 0.00065,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A100 (80GB) GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Input prompt', 'default': ''},
                'system_prompt': {'type': 'string', 'description': 'System prompt', 'default': 'You are a helpful assistant.'},
                'max_tokens': {'type': 'integer', 'description': 'Max output tokens', 'default': 512, 'min': 1, 'max': 4096},
                'temperature': {'type': 'number', 'description': 'Temperature', 'default': 0.7, 'min': 0, 'max': 2},
                'top_p': {'type': 'number', 'description': 'Top P', 'default': 0.95, 'min': 0, 'max': 1},
                'top_k': {'type': 'integer', 'description': 'Top K', 'default': 50, 'min': 0, 'max': 100},
            }),
            'readme': '# Meta Llama 3.1 70B\n\nA highly capable open-source large language model with 70 billion parameters, suitable for dialogue, coding, reasoning, and multilingual tasks.\n\n## Features\n- 70 billion parameter instruction-tuned model\n- 128K token context window\n- Strong performance on coding and math tasks\n- Multilingual support across 8 languages\n- Customizable system prompts for different use cases\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "meta/llama-3.1-70b",\n    input={\n        "prompt": "Explain quantum computing in simple terms",\n        "system_prompt": "You are a helpful assistant.",\n        "max_tokens": 512,\n        "temperature": 0.7\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts prompt, system prompt, max tokens (1-4096), temperature (0-2), top_p, and top_k parameters. Returns generated text.\n\n## Notes\n- Best balance of capability and cost in the Llama 3.1 family\n- Lower temperature values produce more deterministic outputs\n- Released under the Llama 3.1 Community License Agreement',
        },
        {
            'name': 'LLaMA 3.1 405B',
            'slug': 'llama-3.1-405b',
            'description': 'The largest open-source language model, with 405 billion parameters.',
            'creator_username': 'meta',
            'category': 'text-to-text',
            'run_count': 8_900_000,
            'price_text': '$2.25/M input tokens',
            'price_per_unit': 0.00225,
            'is_official': True,
            'status': 'warm',
            'hardware': '8x Nvidia A100 (80GB) GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Prompt', 'default': ''},
                'system_prompt': {'type': 'string', 'description': 'System prompt', 'default': 'You are a helpful assistant.'},
                'max_tokens': {'type': 'integer', 'description': 'Maximum tokens', 'default': 1024, 'min': 1, 'max': 8192},
                'temperature': {'type': 'number', 'description': 'Temperature', 'default': 0.7, 'min': 0, 'max': 2},
            }),
            'readme': '# Meta Llama 3.1 405B\n\nThe flagship Meta Llama model with 405 billion parameters. The largest and most capable open-source language model available.\n\n## Features\n- 405 billion parameters - largest open-source LLM\n- State-of-the-art performance on reasoning benchmarks\n- 128K token context window\n- Competitive with leading proprietary models\n- Instruction-tuned for safe and helpful responses\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "meta/llama-3.1-405b",\n    input={\n        "prompt": "Write a detailed analysis of the economic impact of AI",\n        "max_tokens": 1024,\n        "temperature": 0.7\n    }\n)\nprint(output)\n```\n\n## API\n\nParameters include prompt, system prompt, max tokens (1-8192), and temperature (0-2). Returns generated text.\n\n## Notes\n- Requires 8x A100 80GB GPUs for inference\n- Best suited for complex reasoning and analysis tasks\n- Higher cost but significantly more capable than smaller variants',
        },
        {
            'name': 'LLaMA 3 8B',
            'slug': 'llama-3-8b',
            'description': 'A small, fast, and capable language model from Meta.',
            'creator_username': 'meta',
            'category': 'text-to-text',
            'run_count': 31_000_000,
            'price_text': '$0.05/M input tokens',
            'price_per_unit': 0.00005,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Prompt', 'default': ''},
                'max_tokens': {'type': 'integer', 'description': 'Max tokens', 'default': 512, 'min': 1, 'max': 2048},
                'temperature': {'type': 'number', 'description': 'Temperature', 'default': 0.7, 'min': 0, 'max': 2},
            }),
            'readme': '# Meta Llama 3 8B\n\nA small, efficient language model optimized for everyday tasks. Excellent performance-per-parameter ratio makes it ideal for cost-sensitive applications.\n\n## Features\n- 8 billion parameters - fast and affordable\n- Strong performance for its size class\n- Suitable for chat, summarization, and simple coding\n- Low latency responses\n- Easy to deploy and scale\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "meta/llama-3-8b",\n    input={\n        "prompt": "Summarize the key points of machine learning",\n        "max_tokens": 512,\n        "temperature": 0.7\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts prompt, max tokens (1-2048), and temperature (0-2). Returns generated text.\n\n## Notes\n- Most cost-effective model in the Llama 3 family\n- Best for straightforward tasks where speed matters more than depth\n- Runs on a single A40 GPU for affordable deployment',
        },
        {
            'name': 'Mixtral 8x7B',
            'slug': 'mixtral-8x7b',
            'description': 'A high-quality Mixture of Experts (MoE) model with open weights by Mistral AI.',
            'creator_username': 'mistralai',
            'category': 'text-to-text',
            'run_count': 5_600_000,
            'price_text': '$0.30/M input tokens',
            'price_per_unit': 0.0003,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A100 (80GB) GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Input prompt', 'default': ''},
                'max_tokens': {'type': 'integer', 'description': 'Max tokens', 'default': 1024, 'min': 1, 'max': 4096},
                'temperature': {'type': 'number', 'description': 'Temperature', 'default': 0.7, 'min': 0, 'max': 2},
                'top_p': {'type': 'number', 'description': 'Top P', 'default': 0.9, 'min': 0, 'max': 1},
            }),
            'readme': '# Mixtral 8x7B\n\nA Mixture of Experts model from Mistral AI delivering high performance with efficient inference. Uses sparse expert routing for better quality at lower compute cost.\n\n## Features\n- Mixture of Experts (MoE) architecture with 8 expert networks\n- Only 2 experts active per token for efficient inference\n- 32K token context window\n- Outperforms Llama 2 70B on most benchmarks\n- Strong performance on code and reasoning\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "mistralai/mixtral-8x7b",\n    input={\n        "prompt": "Write a Python function to calculate Fibonacci numbers",\n        "max_tokens": 1024,\n        "temperature": 0.7,\n        "top_p": 0.9\n    }\n)\nprint(output)\n```\n\n## API\n\nParameters include prompt, max tokens (1-4096), temperature (0-2), and top_p (0-1). Returns generated text.\n\n## Notes\n- MoE architecture means only a fraction of parameters are active per inference\n- Excellent for coding and technical writing tasks\n- Released under Apache 2.0 license',
        },
        {
            'name': 'Mistral 7B Instruct',
            'slug': 'mistral-7b-instruct',
            'description': 'An instruction fine-tuned version of Mistral 7B, a small but powerful language model.',
            'creator_username': 'mistralai',
            'category': 'text-to-text',
            'run_count': 4_200_000,
            'price_text': '$0.05/M input tokens',
            'price_per_unit': 0.00005,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Prompt', 'default': ''},
                'max_tokens': {'type': 'integer', 'description': 'Max output tokens', 'default': 512, 'min': 1, 'max': 2048},
                'temperature': {'type': 'number', 'description': 'Temperature', 'default': 0.7, 'min': 0, 'max': 2},
            }),
            'readme': '# Mistral 7B Instruct\n\nA small but powerful instruction-tuned language model from Mistral AI. Optimized for following instructions while maintaining fast inference speeds.\n\n## Features\n- 7 billion parameters with excellent instruction following\n- Fast inference on modest hardware\n- Strong coding and reasoning abilities for its size\n- Sliding window attention for efficient long-context processing\n- Apache 2.0 open-source license\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "mistralai/mistral-7b-instruct",\n    input={\n        "prompt": "Explain the difference between TCP and UDP",\n        "max_tokens": 512,\n        "temperature": 0.7\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts prompt, max output tokens (1-2048), and temperature (0-2). Returns generated text.\n\n## Notes\n- Best value model for instruction-following tasks\n- Comparable to larger models on many benchmarks\n- Ideal for chatbots, Q&A, and content generation at scale',
        },
        # Audio
        {
            'name': 'Whisper',
            'slug': 'whisper',
            'description': 'Convert speech in audio to text, with support for 90+ languages.',
            'creator_username': 'openai',
            'category': 'audio',
            'run_count': 18_000_000,
            'price_text': '$0.003/sec',
            'price_per_unit': 0.003,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia T4 GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'audio': {'type': 'string', 'description': 'Audio file URL', 'format': 'uri'},
                'model': {'type': 'string', 'description': 'Whisper model size', 'default': 'large-v3', 'enum': ['tiny', 'base', 'small', 'medium', 'large-v3']},
                'language': {'type': 'string', 'description': 'Language code (optional, auto-detected)'},
                'transcription': {'type': 'string', 'description': 'Output format', 'default': 'plain text', 'enum': ['plain text', 'srt', 'vtt']},
                'translate': {'type': 'boolean', 'description': 'Translate to English', 'default': False},
            }),
            'readme': '# Whisper\n\nOpenAI Whisper is a general-purpose speech recognition model supporting 90+ languages. Trained on a large dataset of diverse audio, it achieves near-human accuracy on many benchmarks.\n\n## Features\n- Speech-to-text in 90+ languages\n- Automatic language detection\n- Multiple model sizes (tiny, base, small, medium, large-v3)\n- Output formats: plain text, SRT subtitles, VTT subtitles\n- Optional translation to English from any supported language\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "openai/whisper",\n    input={\n        "audio": "https://example.com/speech.mp3",\n        "model": "large-v3",\n        "transcription": "plain text"\n    }\n)\nprint(output)\n```\n\n## API\n\nProvide an audio file URL, model size, optional language code, output format, and translate flag. Returns transcribed text or subtitle file.\n\n## Notes\n- large-v3 provides the best accuracy but is slower\n- Use smaller models (tiny, base) for real-time applications\n- Set translate=True to translate any language to English',
        },
        {
            'name': 'MusicGen',
            'slug': 'musicgen',
            'description': 'Generate music from a prompt or melody.',
            'creator_username': 'meta',
            'category': 'audio',
            'run_count': 6_700_000,
            'price_text': '$0.03/sec',
            'price_per_unit': 0.03,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'audio',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Music description prompt', 'default': ''},
                'duration': {'type': 'integer', 'description': 'Duration in seconds', 'default': 8, 'min': 1, 'max': 30},
                'model_version': {'type': 'string', 'description': 'Model version', 'default': 'large', 'enum': ['small', 'medium', 'large']},
                'normalization_strategy': {'type': 'string', 'description': 'Audio normalization', 'default': 'loudness', 'enum': ['loudness', 'clip', 'peak', 'rms']},
            }),
            'readme': '# MusicGen\n\nA simple and controllable model for music generation from Meta. Generate high-quality music from text descriptions or melody conditioning.\n\n## Features\n- Text-to-music generation from natural language descriptions\n- Controllable duration (1-30 seconds)\n- Multiple model versions (small, medium, large)\n- Audio normalization options (loudness, clip, peak, rms)\n- High-quality 32kHz audio output\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "meta/musicgen",\n    input={\n        "prompt": "An upbeat electronic dance track with synth leads",\n        "duration": 12,\n        "model_version": "large"\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts a music description prompt, duration in seconds, model version, and normalization strategy. Returns an audio file URL.\n\n## Notes\n- Larger model versions produce higher quality audio\n- Be specific about genre, instruments, mood, and tempo in prompts\n- Generated audio is royalty-free for commercial use',
        },
        # Video
        {
            'name': 'Stable Video Diffusion',
            'slug': 'stable-video-diffusion',
            'description': 'Animate your images with Stable Video Diffusion.',
            'creator_username': 'stability-ai',
            'category': 'video',
            'run_count': 3_400_000,
            'price_text': '$0.07 per video',
            'price_per_unit': 0.07,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A40 (Large) GPU',
            'output_type': 'video',
            'input_schema': json.dumps({
                'input_image': {'type': 'string', 'description': 'Input image to animate', 'format': 'uri'},
                'video_length': {'type': 'string', 'description': 'Video length', 'default': '14_frames_with_svd', 'enum': ['14_frames_with_svd', '25_frames_with_svd_xt']},
                'fps': {'type': 'integer', 'description': 'Frames per second', 'default': 6, 'min': 1, 'max': 30},
                'motion_bucket_id': {'type': 'integer', 'description': 'Motion amount', 'default': 127, 'min': 1, 'max': 255},
                'cond_aug': {'type': 'number', 'description': 'Conditioning augmentation', 'default': 0.02, 'min': 0, 'max': 1},
            }),
            'readme': '# Stable Video Diffusion\n\nAnimate still images into short videos using diffusion-based generation. Transform any image into a smooth, coherent video clip.\n\n## Features\n- Image-to-video animation from a single input image\n- Two video length options: 14 frames (SVD) or 25 frames (SVD-XT)\n- Configurable frames per second (1-30 FPS)\n- Motion amount control via motion_bucket_id\n- Conditioning augmentation for varied results\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "stability-ai/stable-video-diffusion",\n    input={\n        "input_image": "https://example.com/landscape.jpg",\n        "video_length": "14_frames_with_svd",\n        "fps": 6,\n        "motion_bucket_id": 127\n    }\n)\nprint(output)\n```\n\n## API\n\nProvide an input image URL, video length preset, FPS, motion bucket ID (1-255), and conditioning augmentation. Returns a video file URL.\n\n## Notes\n- Higher motion_bucket_id values produce more movement\n- Works best with images that have clear subjects and depth\n- Use SVD-XT (25 frames) for longer, smoother animations',
        },
        {
            'name': 'AnimateDiff Lightning',
            'slug': 'animatediff-lightning',
            'description': 'Lightning-fast text-to-video generation.',
            'creator_username': 'lucataco',
            'category': 'video',
            'run_count': 1_800_000,
            'price_text': '$0.04 per video',
            'price_per_unit': 0.04,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'video',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt for video', 'default': ''},
                'negative_prompt': {'type': 'string', 'description': 'Negative prompt', 'default': ''},
                'width': {'type': 'integer', 'description': 'Width', 'default': 512, 'min': 256, 'max': 1024},
                'height': {'type': 'integer', 'description': 'Height', 'default': 512, 'min': 256, 'max': 1024},
                'num_frames': {'type': 'integer', 'description': 'Number of frames', 'default': 16, 'min': 4, 'max': 32},
            }),
            'readme': '# AnimateDiff Lightning\n\nGenerate short video animations from text descriptions at lightning speed. Optimized for fast text-to-video generation.\n\n## Features\n- Text-to-video generation from natural language prompts\n- Fast inference with lightning distillation\n- Configurable resolution (256-1024 pixels)\n- Adjustable frame count (4-32 frames)\n- Negative prompt support for quality control\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "lucataco/animatediff-lightning",\n    input={\n        "prompt": "A cat playing piano in a jazz club",\n        "width": 512,\n        "height": 512,\n        "num_frames": 16\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts prompt, negative prompt, width, height, and number of frames. Returns a video file URL.\n\n## Notes\n- Lower resolutions generate faster and more coherently\n- 16 frames is a good default for short clips\n- Use negative prompts like "blurry, low quality" for better results',
        },
        # Image-to-text
        {
            'name': 'BLIP-2',
            'slug': 'blip-2',
            'description': 'Answer questions about images with BLIP-2.',
            'creator_username': 'lucataco',
            'category': 'image-to-text',
            'run_count': 2_400_000,
            'price_text': '$0.01 per query',
            'price_per_unit': 0.01,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia T4 GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Input image', 'format': 'uri'},
                'question': {'type': 'string', 'description': 'Question about the image', 'default': 'What is this?'},
            }),
            'readme': '# BLIP-2\n\nVisual question answering with BLIP-2 (Bootstrapping Language-Image Pre-training). Ask questions about images and receive natural language answers.\n\n## Features\n- Visual question answering (VQA)\n- Image captioning and description\n- Zero-shot visual reasoning\n- Works with photos, diagrams, screenshots, and artwork\n- Natural language responses to open-ended questions\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "lucataco/blip-2",\n    input={\n        "image": "https://example.com/photo.jpg",\n        "question": "What objects are visible in this image?"\n    }\n)\nprint(output)\n```\n\n## API\n\nProvide an image URL and a question about the image. Returns a text answer.\n\n## Notes\n- More specific questions yield more detailed answers\n- Works well for identifying objects, counting, describing scenes\n- Can handle abstract questions about mood, style, or composition',
        },
        {
            'name': 'LLaVA 13B',
            'slug': 'llava-13b',
            'description': 'Visual instruction tuning towards large language and vision models with GPT-4 level capabilities.',
            'creator_username': 'lucataco',
            'category': 'image-to-text',
            'run_count': 1_500_000,
            'price_text': '$0.08 per query',
            'price_per_unit': 0.08,
            'is_official': False,
            'status': 'warm',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'text',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Input image', 'format': 'uri'},
                'prompt': {'type': 'string', 'description': 'Prompt / question', 'default': 'Describe this image in detail.'},
                'max_tokens': {'type': 'integer', 'description': 'Max tokens', 'default': 1024, 'min': 1, 'max': 4096},
                'temperature': {'type': 'number', 'description': 'Temperature', 'default': 0.2, 'min': 0, 'max': 1},
            }),
            'readme': '# LLaVA 13B\n\nA large language and vision assistant combining visual understanding with language capabilities. Achieves GPT-4 level visual reasoning on some tasks.\n\n## Features\n- Detailed image description and analysis\n- Visual question answering with long-form responses\n- Multi-turn visual conversation\n- Understanding of text within images (OCR-like)\n- Configurable response length and creativity\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "lucataco/llava-13b",\n    input={\n        "image": "https://example.com/chart.png",\n        "prompt": "Describe this image in detail.",\n        "max_tokens": 1024,\n        "temperature": 0.2\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts an image URL, text prompt/question, max tokens (1-4096), and temperature (0-1). Returns detailed text analysis.\n\n## Notes\n- Lower temperature (0.1-0.3) produces more factual descriptions\n- Higher temperature (0.5-1.0) produces more creative interpretations\n- Works well for charts, documents, screenshots, and natural photos',
        },
        # Additional models for variety
        {
            'name': 'DALL-E 3',
            'slug': 'dall-e-3',
            'description': 'Generate images from text prompts with DALL-E 3.',
            'creator_username': 'openai',
            'category': 'text-to-image',
            'run_count': 9_800_000,
            'price_text': '$0.04 per image',
            'price_per_unit': 0.04,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia A100 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt', 'default': ''},
                'size': {'type': 'string', 'description': 'Image size', 'default': '1024x1024', 'enum': ['1024x1024', '1792x1024', '1024x1792']},
                'quality': {'type': 'string', 'description': 'Quality', 'default': 'standard', 'enum': ['standard', 'hd']},
                'style': {'type': 'string', 'description': 'Style', 'default': 'vivid', 'enum': ['vivid', 'natural']},
            }),
            'readme': '# DALL-E 3\n\nText-to-image generation by OpenAI with high fidelity, excellent text rendering, and superior prompt adherence.\n\n## Features\n- High-quality text-to-image generation\n- Superior text rendering within images\n- Excellent prompt understanding and following\n- Multiple size options (1024x1024, 1792x1024, 1024x1792)\n- HD quality mode for extra detail\n- Vivid and natural style options\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "openai/dall-e-3",\n    input={\n        "prompt": "A cozy bookstore with a cat napping on the counter",\n        "size": "1024x1024",\n        "quality": "hd",\n        "style": "vivid"\n    }\n)\nprint(output)\n```\n\n## API\n\nAccepts prompt, size, quality (standard/hd), and style (vivid/natural). Returns generated image URL.\n\n## Notes\n- HD quality produces more detailed images at slightly higher cost\n- "Vivid" style produces more dramatic, hyper-real images\n- "Natural" style produces more realistic, less stylized results',
        },
        {
            'name': 'Stable Diffusion Inpainting',
            'slug': 'stable-diffusion-inpainting',
            'description': 'Fill in masked parts of images with Stable Diffusion inpainting.',
            'creator_username': 'stability-ai',
            'category': 'image-to-image',
            'run_count': 7_200_000,
            'price_text': '$0.04 per image',
            'price_per_unit': 0.04,
            'is_official': True,
            'status': 'cold',
            'hardware': 'Nvidia A40 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'prompt': {'type': 'string', 'description': 'Text prompt', 'default': ''},
                'image': {'type': 'string', 'description': 'Input image', 'format': 'uri'},
                'mask': {'type': 'string', 'description': 'Mask image', 'format': 'uri'},
                'num_inference_steps': {'type': 'integer', 'description': 'Steps', 'default': 25, 'min': 1, 'max': 50},
                'guidance_scale': {'type': 'number', 'description': 'Guidance', 'default': 7.5, 'min': 1, 'max': 20},
            }),
            'readme': '# Stable Diffusion Inpainting\n\nFill in masked regions of images using text-guided inpainting. Replace, modify, or extend parts of an image guided by natural language descriptions.\n\n## Features\n- Text-guided image inpainting and editing\n- Fill in masked regions with AI-generated content\n- Seamless blending with surrounding image context\n- Adjustable guidance scale and inference steps\n- Works with any image and binary mask pair\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "stability-ai/stable-diffusion-inpainting",\n    input={\n        "prompt": "a golden retriever sitting on grass",\n        "image": "https://example.com/park-scene.jpg",\n        "mask": "https://example.com/park-mask.png",\n        "guidance_scale": 7.5\n    }\n)\nprint(output)\n```\n\n## API\n\nRequires a text prompt, source image URL, and mask image URL. Optional parameters include inference steps and guidance scale.\n\n## Notes\n- Mask should be a black-and-white image (white = area to inpaint)\n- Higher guidance scale follows the prompt more closely\n- Works best when the inpainted area has clear context from surrounding pixels',
        },
        {
            'name': 'Segment Anything',
            'slug': 'sam',
            'description': 'Segment any object in any image with Meta Segment Anything Model.',
            'creator_username': 'meta',
            'category': 'image-to-image',
            'run_count': 4_100_000,
            'price_text': '$0.02 per image',
            'price_per_unit': 0.02,
            'is_official': True,
            'status': 'warm',
            'hardware': 'Nvidia T4 GPU',
            'output_type': 'image',
            'input_schema': json.dumps({
                'image': {'type': 'string', 'description': 'Input image', 'format': 'uri'},
                'points': {'type': 'string', 'description': 'Point prompts as [[x,y], ...]', 'default': ''},
                'labels': {'type': 'string', 'description': 'Point labels (1=foreground, 0=background)', 'default': ''},
            }),
            'readme': '# Segment Anything (SAM)\n\nMeta AI\'s model for segmenting any object in any image. Provides precise object masks with point or box prompts.\n\n## Features\n- Segment any object in any image with a single click\n- Point-based prompting (click on objects to segment)\n- Box-based prompting for region selection\n- Multiple mask generation for ambiguous prompts\n- Zero-shot segmentation without training\n\n## Usage\n\n```python\nimport replicate\n\noutput = replicate.run(\n    "meta/sam",\n    input={\n        "image": "https://example.com/photo.jpg",\n        "points": "[[450, 300]]",\n        "labels": "1"\n    }\n)\nprint(output)\n```\n\n## API\n\nProvide an image URL, point coordinates as a JSON array, and labels (1=foreground, 0=background). Returns segmentation mask(s).\n\n## Notes\n- Use label 1 to include an object, label 0 to exclude\n- Multiple points can refine the segmentation\n- Works on any type of image without domain-specific training',
        },
    ]

    models = {}
    now = datetime.utcnow()
    for i, md in enumerate(models_data):
        creator = creators[md.pop('creator_username')]
        # vary updated_at so models show different "X ago" values
        md['updated_at'] = now - timedelta(days=random.randint(0, 60), hours=random.randint(0, 23))
        md['created_at'] = md['updated_at'] - timedelta(days=random.randint(30, 365))
        md['creator_id'] = creator.id
        md['latest_version'] = generate_id()
        m = Model(**md)
        db.session.add(m)
        db.session.flush()
        models[md['slug']] = m

        # Create a version for each model
        v = Version(
            version_id=md['latest_version'],
            model_id=m.id,
            docker_image=f'r8.im/{creator.username}/{md["slug"]}@sha256:{generate_id()*3}',
            openapi_schema=md.get('input_schema', '{}'),
            created_at=md['updated_at'],
        )
        db.session.add(v)

    # ── Collections ───────────────────────────────────────────
    collections_data = [
        {
            'name': 'Generate images',
            'slug': 'generate-images',
            'description': 'Models that generate images from text prompts or other images.',
            'editorial_content': 'Image generation has advanced rapidly with diffusion models. FLUX from Black Forest Labs represents the current state of the art, while Stable Diffusion remains highly popular for its flexibility and open weights. Choose FLUX.1 [dev] for the best balance of quality and speed, or SDXL for maximum customizability.',
            'model_slugs': ['flux-dev', 'flux-2-pro', 'flux-schnell', 'sdxl', 'stable-diffusion-3.5-large', 'dall-e-3'],
        },
        {
            'name': 'Upscale images',
            'slug': 'upscale-images',
            'description': 'Models that enhance, upscale, and restore images.',
            'editorial_content': 'Image upscaling and restoration models can dramatically improve image quality. Real-ESRGAN is the go-to choice for general upscaling, while CodeFormer specializes in face restoration. These models work well in combination with image generation models.',
            'model_slugs': ['real-esrgan', 'codeformer', 'remove-bg'],
        },
        {
            'name': 'Language models',
            'slug': 'language-models',
            'description': 'Large language models for text generation, analysis, and conversation.',
            'editorial_content': 'Open-source language models have become increasingly capable. Meta Llama 3.1 offers models from 8B to 405B parameters, while Mistral AI provides efficient MoE architectures. These models can be used for chat, coding, reasoning, and much more.',
            'model_slugs': ['llama-3.1-70b', 'llama-3.1-405b', 'llama-3-8b', 'mixtral-8x7b', 'mistral-7b-instruct'],
        },
        {
            'name': 'Audio and speech',
            'slug': 'audio-speech',
            'description': 'Models for speech recognition, music generation, and audio processing.',
            'editorial_content': 'Audio AI spans speech recognition, music generation, and sound synthesis. OpenAI Whisper leads in speech-to-text accuracy across 90+ languages, while Meta MusicGen enables high-quality music generation from text descriptions.',
            'model_slugs': ['whisper', 'musicgen'],
        },
        {
            'name': 'Generate videos',
            'slug': 'generate-videos',
            'description': 'Models that generate or animate videos.',
            'editorial_content': 'Video generation is one of the fastest-evolving areas of AI. Stable Video Diffusion can animate still images into short clips, while AnimateDiff Lightning provides fast text-to-video generation. These models are improving rapidly in quality and length.',
            'model_slugs': ['stable-video-diffusion', 'animatediff-lightning'],
        },
        {
            'name': 'Understand images',
            'slug': 'understand-images',
            'description': 'Models that analyze, caption, and answer questions about images.',
            'editorial_content': 'Vision-language models combine visual understanding with natural language capabilities. BLIP-2 and LLaVA can answer questions about images, generate captions, and perform visual reasoning tasks with impressive accuracy.',
            'model_slugs': ['blip-2', 'llava-13b', 'sam'],
        },
    ]

    for cd in collections_data:
        model_slugs = cd.pop('model_slugs')
        c = Collection(**cd)
        db.session.add(c)
        db.session.flush()
        for slug in model_slugs:
            if slug in models:
                c.models.append(models[slug])

    # ── Predictions ───────────────────────────────────────────
    statuses = ['succeeded', 'succeeded', 'succeeded', 'succeeded', 'failed', 'processing']
    sources = ['api', 'api', 'web']

    # Model-category-appropriate sample inputs
    sample_inputs_by_category = {
        'text-to-image': [
            {'prompt': 'A majestic mountain landscape at sunset with purple clouds'},
            {'prompt': 'A photorealistic portrait of a cat wearing a space helmet'},
            {'prompt': 'Cyberpunk cityscape with neon lights reflecting in rain puddles'},
            {'prompt': 'An oil painting of a serene Japanese garden in autumn'},
            {'prompt': 'A steampunk mechanical owl perched on a clocktower'},
            {'prompt': 'Underwater scene with bioluminescent jellyfish'},
            {'prompt': 'A cozy cabin in a snowy forest with warm light from windows'},
            {'prompt': 'Abstract art with flowing colors inspired by northern lights'},
        ],
        'text-to-text': [
            {'prompt': 'Explain quantum computing in simple terms', 'max_tokens': 512},
            {'prompt': 'Write a Python function to sort a list of dictionaries by key', 'max_tokens': 1024},
            {'prompt': 'What are the main differences between REST and GraphQL?', 'max_tokens': 512},
            {'prompt': 'Summarize the key principles of machine learning', 'max_tokens': 256},
            {'prompt': 'Translate the following to French: Hello, how are you today?', 'max_tokens': 128},
            {'prompt': 'Explain the theory of relativity to a 10-year-old', 'max_tokens': 512},
        ],
        'image-to-image': [
            {'image': 'https://example.com/photo.jpg', 'scale': 4},
            {'image': 'https://example.com/portrait.jpg', 'scale': 2},
            {'image': 'https://example.com/landscape.png', 'scale': 4, 'face_enhance': True},
            {'image': 'https://example.com/old-photo.jpg', 'scale': 2},
            {'image': 'https://example.com/low-res-scan.png', 'scale': 8},
        ],
        'image-to-text': [
            {'image': 'https://example.com/street-scene.jpg', 'question': 'What objects are in this image?'},
            {'image': 'https://example.com/diagram.png', 'question': 'Describe what this diagram shows'},
            {'image': 'https://example.com/food-photo.jpg', 'question': 'What dish is shown in this photo?'},
            {'image': 'https://example.com/animal.jpg', 'prompt': 'Describe this image in detail.'},
        ],
        'video': [
            {'prompt': 'A cat playing piano in a jazz club'},
            {'prompt': 'Timelapse of a flower blooming in a garden'},
            {'prompt': 'A drone flying over a futuristic city at night'},
            {'prompt': 'Ocean waves crashing on a rocky shoreline at sunset'},
        ],
    }

    # Special overrides for specific models that have unique input schemas
    sample_inputs_by_slug = {
        'whisper': [
            {'audio': 'https://example.com/speech.mp3', 'model': 'large-v3'},
            {'audio': 'https://example.com/interview.wav', 'model': 'large-v3', 'language': 'en'},
            {'audio': 'https://example.com/podcast-clip.mp3', 'model': 'medium', 'transcription': 'srt'},
            {'audio': 'https://example.com/lecture.mp3', 'model': 'large-v3', 'translate': True},
            {'audio': 'https://example.com/meeting-recording.wav', 'model': 'large-v3', 'transcription': 'vtt'},
        ],
        'musicgen': [
            {'prompt': 'An upbeat electronic dance track with synth arpeggios', 'duration': 12},
            {'prompt': 'A calm ambient piece with soft piano and rain sounds', 'duration': 16},
            {'prompt': 'A funky bass-driven groove with jazzy chords', 'duration': 8},
            {'prompt': 'Epic orchestral cinematic trailer music', 'duration': 20},
        ],
        'stable-video-diffusion': [
            {'input_image': 'https://example.com/landscape.jpg', 'fps': 6, 'motion_bucket_id': 127},
            {'input_image': 'https://example.com/portrait.jpg', 'fps': 12, 'motion_bucket_id': 180},
            {'input_image': 'https://example.com/cityscape.jpg', 'fps': 8, 'motion_bucket_id': 200},
        ],
        'stable-diffusion-inpainting': [
            {'prompt': 'A golden retriever sitting on the grass', 'image': 'https://example.com/park.jpg', 'mask': 'https://example.com/park-mask.png'},
            {'prompt': 'A vase of sunflowers', 'image': 'https://example.com/table.jpg', 'mask': 'https://example.com/table-mask.png'},
            {'prompt': 'A red sports car', 'image': 'https://example.com/road.jpg', 'mask': 'https://example.com/road-mask.png'},
        ],
        'remove-bg': [
            {'image': 'https://example.com/product-photo.jpg'},
            {'image': 'https://example.com/headshot.jpg'},
            {'image': 'https://example.com/pet-photo.png'},
        ],
        'instantid': [
            {'image': 'https://example.com/face-ref.jpg', 'prompt': 'A portrait in the style of Van Gogh'},
            {'image': 'https://example.com/selfie.jpg', 'prompt': 'Professional headshot in a studio'},
            {'image': 'https://example.com/photo.jpg', 'prompt': 'Astronaut on the moon'},
        ],
        'sam': [
            {'image': 'https://example.com/street-scene.jpg', 'points': '[[450, 300]]', 'labels': '1'},
            {'image': 'https://example.com/group-photo.jpg', 'points': '[[200, 150], [600, 400]]', 'labels': '1,1'},
            {'image': 'https://example.com/room.jpg', 'points': '[[300, 250]]', 'labels': '1'},
        ],
        'blip-2': [
            {'image': 'https://example.com/street-scene.jpg', 'question': 'What objects are in this image?'},
            {'image': 'https://example.com/art-painting.jpg', 'question': 'What style of art is this?'},
            {'image': 'https://example.com/food-plate.jpg', 'question': 'What dish is this?'},
        ],
        'codeformer': [
            {'image': 'https://example.com/old-portrait.jpg', 'codeformer_fidelity': 0.7, 'upscale': 2},
            {'image': 'https://example.com/blurry-face.jpg', 'codeformer_fidelity': 0.5, 'upscale': 2, 'face_upsample': True},
            {'image': 'https://example.com/vintage-photo.png', 'codeformer_fidelity': 0.8, 'background_enhance': True},
        ],
    }

    # Output data templates based on output type
    output_templates = {
        'image': 'https://replicate.delivery/pbxt/mock-output-placeholder.png',
        'text': 'This is a sample model output text response.',
        'audio': 'https://replicate.delivery/pbxt/mock-output-audio.wav',
        'video': 'https://replicate.delivery/pbxt/mock-output-video.mp4',
    }

    for model_slug, model_obj in models.items():
        num_predictions = random.randint(3, 8)
        # Determine which sample inputs to use for this model
        if model_slug in sample_inputs_by_slug:
            model_sample_inputs = sample_inputs_by_slug[model_slug]
        elif model_obj.category in sample_inputs_by_category:
            model_sample_inputs = sample_inputs_by_category[model_obj.category]
        else:
            model_sample_inputs = [{'prompt': 'Sample input'}]

        for j in range(num_predictions):
            status = random.choice(statuses)
            input_data = random.choice(model_sample_inputs)
            output = output_templates.get(model_obj.output_type, '') if status == 'succeeded' else ''
            pred = Prediction(
                prediction_id=generate_id(),
                model_id=model_obj.id,
                status=status,
                source=random.choice(sources),
                input_data=json.dumps(input_data),
                output_data=output,
                total_duration=round(random.uniform(0.5, 45.0), 2) if status != 'processing' else 0,
                created_at=now - timedelta(hours=random.randint(1, 720)),
            )
            db.session.add(pred)

    db.session.commit()
    print(f"Seeded {len(creators_data)} creators, {len(models_data)} models, {len(collections_data)} collections, and predictions.")
