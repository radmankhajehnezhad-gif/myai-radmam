# MyAI — Hugging Face Space (Free-friendly)

This is a simple Gradio app that runs an open-source model (google/flan-t5-small) for text generation.
It does NOT use OpenAI API and therefore does not incur OpenAI costs.

## How to deploy to Hugging Face Spaces (quick)
1. Create a Hugging Face account at https://huggingface.co
2. Go to https://huggingface.co/new-space
3. Choose 'Gradio' as the SDK and 'Public' visibility (free)
4. Upload the files in this repo (`app.py`, `requirements.txt`, `README.md`)
5. Wait for the Space to build. Once ready, share the URL with others.

## Notes and limitations
- This approach uses an open-source model hosted **inside the Space**. Spaces offer free tiers but may have resource limits.
- If the Space runs out of CPU/memory quota or is inactive, it can sleep; availability is generally good for demos.
- Model capability is lower than large OpenAI models; responses are simpler.
- You can enable 'Hardware' to GPU in Space settings if available, but free Spaces may not have persistent GPU.

## Attribution
سازنده: امیر علی قجر
