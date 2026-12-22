<script setup>
import { ref, computed, onBeforeMount } from "vue";
import axios from "axios";
import useProfileStore from "@/stores/profileStore";
import { storeToRefs } from "pinia";

const profileStore = useProfileStore();
const { role } = storeToRefs(profileStore);

const organizers = ref([]);
const loading = ref(false);
const searchText = ref("");

const organizerToAdd = ref({});
const organizerToEdit = ref({});

const organizersPictureRef = ref();
const organizerAddImageUrl = ref();
const organizersEditPictureRef = ref();
const organizerEditImageUrl = ref();

const selectedImage = ref();

async function fetchOrganizers() {
  loading.value = true;

  const r = await axios.get("/api/organizers/");

  organizers.value = r.data;
  loading.value = false;
}

const filteredOrganizers = computed(() => {
    return organizers.value.filter(organizer => {
        return (
            (organizer.name || "").toLowerCase().includes(searchText.value.toLowerCase()) ||
            (organizer.position || "").toLowerCase().includes(searchText.value.toLowerCase()) ||
            (organizer.phone || "").toLowerCase().includes(searchText.value.toLowerCase()) ||
            (organizer.email || "").toLowerCase().includes(searchText.value.toLowerCase())
        );
    });
});

async function onOrganizerEditClick(organizer) {
  organizerToEdit.value = { ...organizer };
  organizerEditImageUrl.value = organizer.image;
}

async function onUpdateOrganizer() {
  const formData = new FormData();

  formData.append("name", organizerToEdit.value.name);
  formData.append("position", organizerToEdit.value.position);
  formData.append("phone", organizerToEdit.value.phone);
  formData.append("email", organizerToEdit.value.email);

  if (organizerToEdit.value.image instanceof File) {
    formData.append("image", organizerToEdit.value.image);
  }

  await axios.put(`/api/organizers/${organizerToEdit.value.id}/`, formData);

  await fetchOrganizers();
}

async function onOrganizerAdd() {
  const formData = new FormData();

  formData.append("name", organizerToAdd.value.name);
  formData.append("position", organizerToAdd.value.position);
  formData.append("phone", organizerToAdd.value.phone);
  formData.append("email", organizerToAdd.value.email);

  formData.append("image", organizersPictureRef.value.files[0]);

  await axios.post("/api/organizers/", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });

  await fetchOrganizers();
}

function organizersAddPictureChange() {
  const file = organizersPictureRef.value.files[0];

  if (file) {
    organizerAddImageUrl.value = URL.createObjectURL(file);
  }
}

function organizersEditPictureChange() {
  const file = organizersEditPictureRef.value.files[0];

  if (file) {
    organizerToEdit.value.image = file;
    organizerEditImageUrl.value = URL.createObjectURL(file);
  }
}

function onImageClick(image) {
  selectedImage.value = image;
}

async function onRemoveClick(organizer) {
  await axios.delete(`/api/organizers/${organizer.id}/`);

  await fetchOrganizers();
}

onBeforeMount(async () => {
  await fetchOrganizers();
});
</script>


<template>
  <div class="container-fluid">
    <div class="p-2" v-if="role === 2">
      <form @submit.prevent.stop="onOrganizerAdd">
        <div class="row">
          <div class="col">
            <div class="form-floating">
              <input
                type="text"
                class="form-control"
                v-model="organizerToAdd.name"
                required
              />
              <label>Имя</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <input
                type="text"
                class="form-control"
                v-model="organizerToAdd.position"
                required
              />
              <label>Должность</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <input
                type="text"
                class="form-control"
                v-model="organizerToAdd.phone"
                required
              />
              <label>Телефон</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <input
                type="email"
                class="form-control"
                v-model="organizerToAdd.email"
                required
              />
              <label>Email</label>
            </div>
          </div>
        </div>

        <div class="row mt-2">
          <div class="col">
            <label class="form-label">Фотография</label>

            <input
              type="file"
              class="form-control"
              ref="organizersPictureRef"
              accept="image/*"
              @change="organizersAddPictureChange"
            />
          </div>

          <div class="col-auto">
            <img
              v-if="organizerAddImageUrl"
              :src="organizerAddImageUrl"
              class="organizer-preview"
              alt=""
              @click="onImageClick(organizerAddImageUrl)"
              data-bs-toggle="modal"
              data-bs-target="#imageModal"
            />
          </div>

          <div class="col-auto d-flex align-items-end mt-2">
            <button class="btn btn-primary">Добавить</button>
          </div>
        </div>
      </form>
    </div>
    

    <div class="modal fade" id="editOrganizerModal" tabindex="-1" v-if="role === 2">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h1 class="modal-title fs-5">Редактировать</h1>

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
                  <input
                    type="text"
                    class="form-control"
                    v-model="organizerToEdit.name"
                  />
                  <label>Имя</label>
                </div>
              </div>

              <div class="col">
                <div class="form-floating">
                  <input
                    type="text"
                    class="form-control"
                    v-model="organizerToEdit.position"
                  />
                  <label>Должность</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <div class="form-floating">
                  <input
                    type="text"
                    class="form-control"
                    v-model="organizerToEdit.phone"
                  />
                  <label>Телефон</label>
                </div>
              </div>

              <div class="col">
                <div class="form-floating">
                  <input
                    type="email"
                    class="form-control"
                    v-model="organizerToEdit.email"
                  />
                  <label>Email</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <label class="form-label"> Фотография </label>

                <input
                  type="file"
                  class="form-control"
                  ref="organizersEditPictureRef"
                  accept="image/*"
                  @change="organizersEditPictureChange"
                />
              </div>

              <div class="col">
                <label class="form-label"> Текущая картинка </label>

                <div v-if="organizerToEdit.image">
                  <img
                    :src="organizerEditImageUrl"
                    class="organizer-preview"
                    alt=""
                    @click="onImageClick(organizerEditImageUrl)"
                    data-bs-toggle="modal"
                    data-bs-target="#imageModal"
                  />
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
              @click="onUpdateOrganizer"
            >
              Сохранить
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="modal fade" id="imageModal" tabindex="-1">
      <div class="modal-dialog modal-lg">
        <div class="modal-content">
          <div class="modal-header">
            <h1 class="modal-title fs-5">Просмотр изображения</h1>

            <button
              type="button"
              class="btn-close"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>
          </div>

          <div class="modal-body text-center">
            <img :src="selectedImage" class="img-fluid" alt="" />
          </div>

          <div class="modal-footer">
            <button
              type="button"
              class="btn btn-secondary"
              data-bs-dismiss="modal"
            >
              Закрыть
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="container mt-3">
      <div class="mb-3">
          <label for="searchInput" class="form-label">
              Поиск по организаторам:
          </label>

          <input
              id="searchInput"
              type="text"
              class="form-control"
              v-model="searchText"
              placeholder="Введите имя, должность, телефон или email"
          >
      </div>
    </div>

    <div v-if="!loading && filteredOrganizers.length === 0">
        Организаторы не найдены.
    </div>

    <div v-if="loading">Гружу...</div>

    <div>
      <div v-for="item in filteredOrganizers" :key="item.id" class="organizer-item">
        <div class="organizer-content">
          <div class="organizer-info">
            <div class="organizer-header">
              <h5 class="organizer-title">{{ item.name }}</h5>
            </div>

            <div class="organizer-details">
              <div>
                <span class="detail-label">Должность</span>
                <span>{{ item.position }}</span>
              </div>

              <div>
                <span class="detail-label">Телефон</span>
                <span>{{ item.phone }}</span>
              </div>

              <div>
                <span class="detail-label">Email</span>
                <span>{{ item.email }}</span>
              </div>
            </div>
          </div>

          <div class="organizer-media">
            <img
              v-if="item.image"
              :src="item.image"
              class="organizer-image"
              alt=""
              @click="onImageClick(item.image)"
              data-bs-toggle="modal"
              data-bs-target="#imageModal"
            />

            <div v-if="role === 2" class="organizer-admin-actions">
              <button
                class="btn btn-success"
                @click="onOrganizerEditClick(item)"
                data-bs-toggle="modal"
                data-bs-target="#editOrganizerModal"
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
    </div>
  </div>
</template>


<style lang="scss" scoped>
.organizer-item {
  padding: 15px;
  margin: 10px 0;
  border: 1px solid silver;
  border-radius: 8px;
}

.organizer-content {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 15px;
  align-items: center;
}

.organizer-header {
  margin-bottom: 10px;
}

.organizer-title {
  margin: 0;
}

.organizer-details {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  padding: 15px;
  background-color: #f8f9fa;
  border-radius: 8px;
}

.organizer-details > div {
  display: flex;
  flex-direction: column;
}

.detail-label {
  color: #777;
  font-size: 13px;
}

.organizer-media {
  display: flex;
  align-items: center;
  gap: 10px;
}

.organizer-image {
  max-width: 200px;
  max-height: 150px;
  object-fit: contain;
  cursor: pointer;
}

.organizer-preview {
  max-width: 200px;
  max-height: 100px;
  object-fit: contain;
  cursor: pointer;
}

.organizer-admin-actions {
  display: flex;
  flex-direction: column;
  gap: 8px;
}
</style>