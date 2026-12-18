<script setup>
import axios from "axios";
import { ref } from "vue";
import useProfileStore from "@/stores/profileStore";
import { storeToRefs } from 'pinia';

const profileStore = useProfileStore();

const username = ref("");
const password = ref("");

async function onLoginClick() {
    profileStore.login(username.value, password.value)
}
</script>

<template>
  <div class="login-container">
    <form class="login-form" @submit.prevent.stop="onLoginClick">
      <h4 class="login-title">Вход в систему</h4>

      <div class="mb-3">
        <label class="form-label">Логин</label>
        <input
          v-model="username"
          required
          type="text"
          class="form-control"
        />
      </div>

      <div class="mb-3">
        <label class="form-label">Пароль</label>
        <input
          v-model="password"
          required
          type="password"
          class="form-control"
        />
      </div>

      <button class="btn btn-primary w-100">
        Войти
      </button>
    </form>
  </div>
</template>

<style>
.login-container {
  display: flex;
  justify-content: center;
  padding: 30px 15px;
}

.login-form {
  width: 100%;
  max-width: 350px;
  padding: 20px;
  border: 1px solid silver;
  border-radius: 8px;
}

.login-title {
  margin-bottom: 20px;
  text-align: center;
}
</style>