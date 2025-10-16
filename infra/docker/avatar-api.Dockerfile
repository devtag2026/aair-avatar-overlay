FROM node:20-alpine
WORKDIR /app
COPY packages/avatar-api/package.json packages/avatar-api/tsconfig.json ./
RUN npm i -g pnpm@9
RUN pnpm install --prod=false
COPY packages/avatar-api/src ./src
RUN pnpm run build
EXPOSE 8080
CMD ["node","dist/index.js"]
