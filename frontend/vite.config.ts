import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

const BACKEND = "http://127.0.0.1:8001";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      // Auth
      "/register": { target: BACKEND, changeOrigin: true },
      "/login": { target: BACKEND, changeOrigin: true },
      "/me": { target: BACKEND, changeOrigin: true },

      // User / Profile
      "/profile": { target: BACKEND, changeOrigin: true },
      "/document": { target: BACKEND, changeOrigin: true },

      // AI Features
      "/chatbot": { target: BACKEND, changeOrigin: true },
      "/rag": { target: BACKEND, changeOrigin: true },
      "/rag-chat": { target: BACKEND, changeOrigin: true },
      "/resume-analyzer": { target: BACKEND, changeOrigin: true },
      "/resume-chatbot": { target: BACKEND, changeOrigin: true },
      "/resume-assistant": {target: BACKEND,changeOrigin: true,},
      "/ats": { target: BACKEND, changeOrigin: true },
      "/skill-gap": { target: BACKEND, changeOrigin: true },
      "/interview": { target: BACKEND, changeOrigin: true },
      "/career": { target: BACKEND, changeOrigin: true },
      "/career-copilot": { target: BACKEND, changeOrigin: true },
      "/memory": { target: BACKEND, changeOrigin: true },
      "/knowledge-graph": { target: BACKEND, changeOrigin: true },

      // Job & Application
      "/job-search": { target: BACKEND, changeOrigin: true },
      "/job-match": { target: BACKEND, changeOrigin: true },
      "/job-recommendation": { target: BACKEND, changeOrigin: true },
      "/application-tracker": { target: BACKEND, changeOrigin: true },

      // Dashboards
      "/dashboard": { target: BACKEND, changeOrigin: true },
      "/user-dashboard": { target: BACKEND, changeOrigin: true },
      "/hr-dashboard": { target: BACKEND, changeOrigin: true },
      "/company-dashboard": { target: BACKEND, changeOrigin: true },

      // Recruiter Pipeline
      "/candidates": { target: BACKEND, changeOrigin: true },
      "/candidate-upload": { target: BACKEND, changeOrigin: true },
      "/candidate-ranking": { target: BACKEND, changeOrigin: true },
      "/candidate-evaluation": { target: BACKEND, changeOrigin: true },
      "/candidate-status": { target: BACKEND, changeOrigin: true },
      "/hiring-decision": { target: BACKEND, changeOrigin: true },
      "/recruiter-agent": { target: BACKEND, changeOrigin: true },
      "/recruiter-agent-chat": { target: BACKEND, changeOrigin: true },
      "/recruiter-chatgpt": { target: BACKEND, changeOrigin: true },

      // Interview Management
      "/interview-management": { target: BACKEND, changeOrigin: true },
    },
  },
});
