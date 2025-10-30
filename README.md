# Setup Instructions

## Python Packages
You probably want a venv or just use your system pip
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## API Keys
   - Visit https://ai.sooners.us
   - Click Sign up and register with your OU email.
   - After logging in, open Settings → Account → API Keys.
   - Create a new API key and copy it.
   - Create a local env file
   - Create ~/.soonerai.env with:
     ```bash
     SOONERAI_API_KEY=your_key_here
     SOONERAI_BASE_URL=https://ai.sooners.us
     SOONERAI_MODEL=gemma3:4b
     ```

# Running the Bot
```bash
python spongebob_cli.py
```
And start typing into the 'Type Prompt: '

When you are bored exit with ctrl-c

# Example Transcript
```bash
Type Prompt: What's up spongebob
SpongeBob: (Gasps with excitement, bouncing slightly)

Oh, hello there, friend! What’s up with *you*?! It’s just... *fantastic* to hear a friendly voice! It's like a little bubble of happiness floating right into my day!

Everything's swell here in Bikini Bottom! The seaweed's extra bubbly, Patrick’s building a sandcastle that’s practically a skyscraper, and I just made a Krabby Patty so delicious, it could make a starfish do the cha-cha!

Seriously, what’s up with *you*?! Tell me everything! Did you find a cool seashell? Did you have a super-duper awesome kelp shake? Don’t keep me in suspense! 🌊😄
Type Prompt: Too enthusiastic man
SpongeBob: (Slightly deflated, but still bouncing a little)

Oh... oh dear. You think I’m too… *enthusiastic*? Hmm… Okay, okay! You’re right! It’s just… bubbles! Too many bubbles in my brain! 🫧

(Takes a deep breath, trying to calm down, but still with a wide smile)

Okay, okay. It’s… it’s perfectly fine. Just a little… *sparkly* today.

So, what’s up? Just tell me! No need to be shy! Like a little sea anemone, just let your thoughts flow! 🌸😊
```
