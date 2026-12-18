<script setup>
import { ref, computed, onBeforeMount } from "vue";
import axios from "axios";

const eventMaterials = ref([]);
const events = ref([]);
const loading = ref(false);
const searchText = ref("");

const eventMaterialToAdd = ref({});
const eventMaterialToEdit = ref({});

const eventMaterialsFileRef = ref();
const eventMaterialsEditFileRef = ref();

async function fetchEventMaterials() {
  loading.value = true;

  const r = await axios.get("/api/event-materials/");

  console.log(r.data);
  eventMaterials.value = r.data;

  loading.value = false;
}

async function fetchEvents() {
  const r = await axios.get("/api/events/");

  console.log(r.data);
  events.value = r.data;
}

const filteredEventMaterials = computed(() => {
    return eventMaterials.value.filter(material => {
        const event = events.value.find(e => e.id === material.event);

        return (
            (material.title || "").toLowerCase().includes(searchText.value.toLowerCase()) ||
            (material.description || "").toLowerCase().includes(searchText.value.toLowerCase()) ||
            (event?.title || "").toLowerCase().includes(searchText.value.toLowerCase())
        );
    });
})

function getEventTitle(material) {
  const event = events.value.find(event => event.id === material.event);

  return event ? event.title : material.event;
}

async function onEventMaterialEditClick(eventMaterial) {
  eventMaterialToEdit.value = { ...eventMaterial };
}

async function onUpdateEventMaterial() {
  const formData = new FormData();

  formData.append("event", eventMaterialToEdit.value.event);
  formData.append("title", eventMaterialToEdit.value.title);
  formData.append("description", eventMaterialToEdit.value.description);

  if (eventMaterialToEdit.value.file instanceof File) {
    formData.append("file", eventMaterialToEdit.value.file);
  }

  await axios.put(
    `/api/event-materials/${eventMaterialToEdit.value.id}/`,
    formData
  );

  await fetchEventMaterials();
}

async function onEventMaterialAdd() {
  const formData = new FormData();

  formData.append("event", eventMaterialToAdd.value.event);
  formData.append("title", eventMaterialToAdd.value.title);
  formData.append("description", eventMaterialToAdd.value.description);
  formData.append("file", eventMaterialsFileRef.value.files[0]);

  await axios.post("/api/event-materials/", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });

  await fetchEventMaterials();
}

function eventMaterialsEditFileChange() {
  eventMaterialToEdit.value.file = eventMaterialsEditFileRef.value.files[0];
}

async function onRemoveClick(eventMaterial) {
  await axios.delete(`/api/event-materials/${eventMaterial.id}/`);

  await fetchEventMaterials();
}

onBeforeMount(async () => {
  await fetchEventMaterials();
  await fetchEvents();
});
</script>


<template>
  <div class="container-fluid">
    <div class="p-2">
      <form @submit.prevent.stop="onEventMaterialAdd">
        <div class="row">
          <div class="col">
            <div class="form-floating">
              <select
                class="form-select"
                v-model="eventMaterialToAdd.event"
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
              <input
                type="text"
                class="form-control"
                v-model="eventMaterialToAdd.title"
                required
              />

              <label>Название материала</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <input
                type="text"
                class="form-control"
                v-model="eventMaterialToAdd.description"
                required
              />

              <label>Описание</label>
            </div>
          </div>
        </div>

        <div class="p-2">
          <div class="col">
            <label class="form-label"> Файл </label>

            <input
              class="form-control"
              type="file"
              ref="eventMaterialsFileRef"
              required
            />
          </div>

          <div class="col-auto mt-2">
            <button class="btn btn-primary">Добавить</button>
          </div>
        </div>
      </form>
    </div>

    <div class="modal fade" id="editEventMaterialModal" tabindex="-1">
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h1 class="modal-title fs-5">Редактировать материал</h1>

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
                  <select
                    class="form-select"
                    v-model="eventMaterialToEdit.event"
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
                  <input
                    type="text"
                    class="form-control"
                    v-model="eventMaterialToEdit.title"
                  />

                  <label>Название материала</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <div class="form-floating">
                  <input
                    type="text"
                    class="form-control"
                    v-model="eventMaterialToEdit.description"
                  />

                  <label>Описание</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <label class="form-label"> Новый файл </label>

                <input
                  class="form-control"
                  type="file"
                  ref="eventMaterialsEditFileRef"
                  @change="eventMaterialsEditFileChange"
                />
              </div>
            </div>

            <div v-if="eventMaterialToEdit.file" class="mt-2">
              <a :href="eventMaterialToEdit.file" target="_blank">
                Открыть текущий файл
              </a>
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
              @click="onUpdateEventMaterial"
            >
              Сохранить
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="container mt-3">
      <div class="mb-3">
          <label for="searchInput" class="form-label">
              Поиск по материалам мероприятий:
          </label>

          <input
              id="searchInput"
              type="text"
              class="form-control"
              v-model="searchText"
              placeholder="Введите название материала, описание или мероприятие"
          >
      </div>
    </div>

    <div v-if="!loading && filteredEventMaterials.length === 0">
      Материалы не найдены.
    </div>

    <div v-if="loading">Гружу...</div>

    <div>
      <div
        v-for="item in filteredEventMaterials"
        :key="item.id"
        class="event-material-item"
      >
        <div class="event-material-info">
          <h5 class="event-material-title">
            {{ item.title }}
          </h5>

          <div class="event-material-details">
            <div>
              <span class="detail-label">Мероприятие</span>
              <span>{{ getEventTitle(item) }}</span>
            </div>

            <div>
              <span class="detail-label">Описание</span>
              <span>{{ item.description }}</span>
            </div>

            <div v-if="item.file">
              <span class="detail-label">Файл</span>
              <a :href="item.file" target="_blank">Открыть файл</a>
            </div>
          </div>
        </div>

        <div class="event-material-actions">
          <button
            class="btn btn-success"
            @click="onEventMaterialEditClick(item)"
            data-bs-toggle="modal"
            data-bs-target="#editEventMaterialModal"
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
.event-material-item {
  padding: 15px;
  margin: 10px 0;
  border: 1px solid silver;
  border-radius: 8px;
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 15px;
  align-items: center;
}

.event-material-title {
  margin-bottom: 10px;
}

.event-material-details {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
}

.event-material-details > div {
  display: flex;
  flex-direction: column;
}

.detail-label {
  color: #777;
  font-size: 13px;
}

.event-material-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
</style>