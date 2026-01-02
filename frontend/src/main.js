import { createApp } from "vue";
import App from "./App.vue";
import router from "./router";
import "./assets/base.css";
import "./assets/theme.css";
import { initAuth } from "./auth";

const app = createApp(App);
app.use(router);
app.mount("#app");

initAuth();
