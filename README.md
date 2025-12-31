# Astrology Content Automation & Social Platform

This repository houses a comprehensive astrology content ecosystem consisting of two main components:
1. **Xpost:** A Python-based automation tool for generating and posting astrology content to X (formerly Twitter).
2. **SocialPulse:** A modern web application (Next.js + Turborepo) for viewing and managing social content.

## 1. Xpost (Automation Bot)

Located in the `Xpost/` directory.

### Features
- **Content Generation:** Uses Google Gemini 2.5 Flash to generate daily astrology insights.
- **Visual Art:** Generates surreal/fantasy astrology artwork using `fal.ai` (Nano Banana model).
- **Social Integration:** Automatically posts combined text and images to X using OAuth 2.0.

### Requirements
- Python 3.x
- Google Gemini API Key
- Fal.ai API Key
- X (Twitter) Developer Account

## 2. SocialPulse (Web Application)

Located in the `SocialPulse/` directory.

### Tech Stack
- **Framework:** Next.js
- **Build System:** Turborepo
- **Styling:** Tailwind CSS
- **Language:** TypeScript

### Setup
```bash
cd SocialPulse
npm install
npm run dev
```

## Configuration

For `Xpost`, create a `.env` file with:
```env
GOOGLE_API_KEY=...
FAL_KEY=...
CLIENT_ID=...
CLIENT_SECRET=...
REDIRECT_URI=...
```
