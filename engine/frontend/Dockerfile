# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
FROM node:22-alpine AS build

WORKDIR /app
# The lockfile pins every package, so each build gets exactly the versions that were tested.
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:1.27-alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80

