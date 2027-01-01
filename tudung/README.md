# Tudung + selendang champagne on a photo (AI inpainting, 2027-01-01)
User: "Editkan gambar ni pakai tudung warna champagne dan selendang champagne". The photo is not committed (private).
1. `python3 mask.py`: MediaPipe selfie_multiclass segments hair, face, body and phone. The mirror reflection on the left
   is excluded.
2. `python3 shape.py`: draws the target shape: a head wrap ellipse + a bawal drape to the chest + a selendang band over
   the left shoulder. The face opening, the phone and the hand stay original.
3. `python3 gen2.py 11 0.72`: pre-fills the shape with champagne `#ECD6B4` with shading, then runs SDXL inpainting
   (`diffusers/stable-diffusion-xl-1.0-inpainting-0.1`, bf16 on CPU, ~4 min) and composites back inside the shape only.
4. `python3 refine.py g2_11.png 3 0.4`: a second low-strength pass for fabric texture, then an OpenCV inpaint on the
   small blue gap by the jaw.
Earlier attempts without the pre-fill/shape (`gen.py`) gave an olive/black hijab and a bump from the dress behind the head.
Needs: `pip install diffusers accelerate` (torch CPU). fp32 SDXL runs out of memory on 15 GB, so use bf16.
