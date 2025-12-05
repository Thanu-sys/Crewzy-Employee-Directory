# frontend/Dockerfile - Development image
FROM node:20-alpine

WORKDIR /app

# Install dependencies
COPY package.json package-lock.json* ./
RUN npm install

# Copy source code
COPY . .

# Expose port for dev server
EXPOSE 5173

# Default command: dev server
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]

