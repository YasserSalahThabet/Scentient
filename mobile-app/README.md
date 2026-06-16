# Scentient Mobile App

React Native app for Scentient personalized fragrance blending.

## Configuration

The app uses environment variables for configuration. These are managed via a `.env` file in the root of the `mobile-app` directory.

### API URL

To change the backend API URL, update the `EXPO_PUBLIC_API_URL` variable in `.env`:

- **Development (local)**: `http://localhost:8000/api/v1`
- **Production**: `https://api.scentient.ai/api/v1` (or your actual deployed URL)

The `src/api/apiClient.ts` uses this variable to initialize the Axios client.

```typescript
const API_BASE_URL = process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000/api/v1';
```

## Setup

1. Install dependencies:
   ```bash
   npm install
   ```
2. Start the development server:
   ```bash
   npm start
   ```
3. Run on a specific platform:
   ```bash
   npm run android
   npm run ios
   npm run web
   ```
