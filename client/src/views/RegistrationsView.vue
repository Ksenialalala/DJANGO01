<script setup>
import { ref, onBeforeMount } from "vue";
import axios from "axios";
import useProfileStore from "@/stores/profileStore";
import { storeToRefs } from "pinia";

const profileStore = useProfileStore();
const { role } = storeToRefs(profileStore);

const registrations = ref([]);
const events = ref([]);
const users = ref([]);
const loading = ref(false);

const registrationToAdd = ref({});
const registrationToEdit = ref({});

async function fetchRegistrations() {
  loading.value = true;
  const r = await axios.get("/api/registrations/");
  console.log(r.data);
  registrations.value = r.data;
  loading.value = false;
}

async function fetchEvents() {
  const r = await axios.get("/api/events/");
  console.log(r.data);
  events.value = r.data;
}

async function fetchUsers() {
  const r = await axios.get("/api/participants/");
  console.log(r.data);
  users.value = r.data;
}

function getUserName(registration) {
  const user = users.value.find(user => user.id === registration.user);

  if (user) {
    const name = `${user.first_name || ""} ${user.last_name || ""}`.trim();

    return name || user.username;
  }

  return registration.user;
}

function getEventTitle(registration) {
  const event = events.value.find(event => event.id === registration.event);

  return event ? event.title : registration.event;
}

function getStatus(status) {
  if (status === "CREATED") return "Создана";
  if (status === "CONFIRMED") return "Подтверждена";
  if (status === "CANCELLED") return "Отменена";
  if (status === "COMPLETED") return "Завершена";

  return status;
}

function formatDate(date) {
  return new Date(date).toLocaleString("ru-RU", {
    day: "2-digit",
    month: "2-digit",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}

async function onRegistrationEditClick(registration) {
  registrationToEdit.value = { ...registration };
}

async function onUpdateRegistration() {
  await axios.put(`/api/registrations/${registrationToEdit.value.id}/`, {
    ...registrationToEdit.value,
  });
  await fetchRegistrations();
}

async function onRegistrationAdd() {
  console.log(registrationToAdd.value);
  await axios.post("/api/registrations/", registrationToAdd.value);
  await fetchRegistrations();
}

async function onRemoveClick(registration) {
  await axios.delete(`/api/registrations/${registration.id}/`);
  await fetchRegistrations();
}

onBeforeMount(async () => {
  await fetchRegistrations();
  await fetchEvents();
  await fetchUsers();
});
</script>

<template>
  <div class="container-fluid">
    <div v-if="role === 2" class="p-2">
      <form @submit.prevent.stop="onRegistrationAdd">
        <div class="row">
          <div class="col">
            <div class="form-floating">
              <select
                class="form-select"
                v-model="registrationToAdd.user"
                required
              >
                <option value="" disabled>Выберите пользователя</option>

                <option v-for="user in users" :key="user.id" :value="user.id">
                  {{ user.username }}
                </option>
              </select>

              <label>Пользователь</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <select
                class="form-select"
                v-model="registrationToAdd.event"
                required
              >
                <option value="" disabled>Выберите мероприятие</option>

                <option
                  v-for="event in events"
                  :key="event.id"
                  :value="event.id"
                >
                  {{ event.title }}
                </option>
              </select>

              <label>Мероприятие</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <select
                class="form-select"
                v-model="registrationToAdd.status"
                required
              >
                <option value="" disabled>Выберите статус</option>

                <option value="CREATED">Создана</option>

                <option value="CONFIRMED">Подтверждена</option>

                <option value="CANCELLED">Отменена</option>

                <option value="COMPLETED">Завершена</option>
              </select>

              <label>Статус</label>
            </div>
          </div>

          <div class="col-auto">
            <button class="btn btn-primary">Добавить</button>
          </div>
        </div>
      </form>
    </div>

    <div class="modal fade" id="editRegistrationModal" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h1 class="modal-title fs-5">Редактировать регистрацию</h1>

            <button
              type="button"
              class="btn-close"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>
          </div>

          <div class="modal-body">
            <div class="row">
              <div class="col">
                <div class="form-floating">
                  <select class="form-select" v-model="registrationToEdit.user">
                    <option
                      v-for="user in users"
                      :key="user.id"
                      :value="user.id"
                    >
                      {{ user.username }}
                    </option>
                  </select>

                  <label>Пользователь</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <div class="form-floating">
                  <select
                    class="form-select"
                    v-model="registrationToEdit.event"
                  >
                    <option
                      v-for="event in events"
                      :key="event.id"
                      :value="event.id"
                    >
                      {{ event.title }}
                    </option>
                  </select>

                  <label>Мероприятие</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <div class="form-floating">
                  <select
                    class="form-select"
                    v-model="registrationToEdit.status"
                  >
                    <option value="CREATED">Создана</option>

                    <option value="CONFIRMED">Подтверждена</option>

                    <option value="CANCELLED">Отменена</option>

                    <option value="COMPLETED">Завершена</option>
                  </select>

                  <label>Статус</label>
                </div>
              </div>
            </div>
          </div>

          <div class="modal-footer">
            <button
              type="button"
              class="btn btn-secondary"
              data-bs-dismiss="modal"
            >
              Закрыть
            </button>

            <button
              type="button"
              class="btn btn-primary"
              data-bs-dismiss="modal"
              @click="onUpdateRegistration"
            >
              Сохранить
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-if="loading">Гружу...</div>

    <div>
      <div v-for="item in registrations" :key="item.id" class="registration-item">
        <div class="registration-info">
          <h5 class="registration-title">
            {{ getEventTitle(item) }}
          </h5>

          <div class="registration-details">
            <div>
              <span class="detail-label">Пользователь</span>
              <span>{{ getUserName(item) }}</span>
            </div>

            <div>
              <span class="detail-label">Статус</span>
              <span>{{ getStatus(item.status) }}</span>
            </div>

            <div>
              <span class="detail-label">Дата регистрации</span>
              <span>{{ formatDate(item.registration_date) }}</span>
            </div>
          </div>
        </div>

        <div class="registration-actions">
          <button
            v-if="role == 2"
            class="btn btn-success"
            @click="onRegistrationEditClick(item)"
            data-bs-toggle="modal"
            data-bs-target="#editRegistrationModal"
          >
            <i class="bi bi-pencil-fill"></i>
          </button>

          <button class="btn btn-danger" @click="onRemoveClick(item)">
            <i class="bi bi-x-circle"></i>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<style lang="scss" scoped>
.registration-item {
  padding: 15px;
  margin: 10px 0;
  border: 1px solid silver;
  border-radius: 8px;
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 15px;
  align-items: center;
}

.registration-title {
  margin-bottom: 10px;
}

.registration-details {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
}

.registration-details > div {
  display: flex;
  flex-direction: column;
}

.detail-label {
  color: #777;
  font-size: 13px;
}

.registration-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
</style>