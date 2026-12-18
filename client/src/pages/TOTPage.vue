<script setup>
import axios from 'axios';
import {ref}  from 'vue';
import QrcodeVue from 'qrcode.vue'

const totp_url = ref("")

const key = ref("")
const status = ref("")

async function onGenerateClick() {
    let r = await axios.post("/api/profile/refresh-totp/");
    totp_url.value = r.data.url;
}


async function checkKey() {
    let r = await axios.post("/api/profile/validate-totp/", {
        key: key.value
    });
    status.value = r.data.status;
}
</script>

<template>
  <div class="totp-container">
    <h4 class="totp-title">Двухфакторная аутентификация</h4>

    <div class="totp-content">
      <p>
        Для настройки двухфакторной аутентификации сгенерируйте QR-код
        и отсканируйте его в приложении-аутентификаторе.
      </p>

      <button
        @click="onGenerateClick"
        class="btn btn-primary"
      >
        Сгенерировать код
      </button>

      <div v-if="totp_url" class="totp-qr">
        <QrcodeVue :size="250" :value="totp_url" />

        <p>Введите код из приложения для проверки:</p>

        <div class="totp-check">
          <input
            class="form-control"
            type="text"
            v-model="key"
            placeholder="Введите код"
          >

          <button
            @click="checkKey"
            class="btn btn-success"
          >
            Проверить
          </button>
        </div>

        <p v-if="status" class="totp-status">
          {{ status }}
        </p>
      </div>
    </div>
  </div>
</template>

<style>
.totp-container {
  padding: 20px;
  margin: 10px 0;
  border: 1px solid silver;
  border-radius: 8px;
}

.totp-title {
  margin-bottom: 15px;
}

.totp-content {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
}

.totp-content > p {
  margin: 0;
  text-align: center;
}

.totp-qr {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 15px;
}

.totp-check {
  display: flex;
  gap: 8px;
  width: 100%;
  max-width: 400px;
}

.totp-status {
  margin: 0;
  font-weight: 500;
}
</style>