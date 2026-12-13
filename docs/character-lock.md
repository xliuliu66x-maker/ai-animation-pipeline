# Character Lock

Image models redraw faces. The lock is procedural, not magical:

1. **One reference sheet.** Same character, several poses, one outfit,
   signature items visible (jacket color, shoes, hairstyle).
2. **First frames from reference.** Every shot's first frame is generated
   with the reference sheet attached; accept only frames matching hairstyle,
   outfit colors and signature items.
3. **Static camera in animation.** Push-ins and close-ups are where faces
   get redrawn into a different person. Keep the camera still and let the
   character move inside the frame.
4. **Atmosphere shots are free.** Shots without the character (sky, street,
   window light) can be generated directly for higher quality.
5. **QA the last frame.** Drift accumulates toward the end of a clip.
