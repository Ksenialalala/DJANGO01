<script setup>
import {computed, ref, onBeforeMount} from 'vue';
import axios from 'axios';

const locations = ref([]);
const loading = ref(false);
const searchText = ref("");
const locationToAdd = ref({});
const locationToEdit = ref({});


async function fetchLocations() {
    loading.value = true;
    const r = await axios.get("/api/locations/");
    console.log(r.data)
    locations.value = r.data;
    loading.value = false;
}

const filteredLocations = computed(() => {
    return locations.value.filter(location => {
        return (
            (location.name || "").toLowerCase().includes(searchText.value.toLowerCase()) ||
            (location.address || "").toLowerCase().includes(searchText.value.toLowerCase())
        );
    });
});

async function onLocationEditClick(location) {
    locationToEdit.value = {...location};
}

async function onUpdateLocation() {
    await axios.put(`/api/locations/${locationToEdit.value.id}/`, {
        ...locationToEdit.value
    })
    await fetchLocations();
}

async function onLocationAdd() {
    console.log(locationToAdd.value);
    
    await axios.post("/api/locations/", locationToAdd.value);
    await fetchLocations();
}

async function onRemoveClick(location) {
    await axios.delete(`/api/locations/${location.id}/`)
    await fetchLocations();
}

onBeforeMount(async () => {
    await fetchLocations()
})

</script>

<template>
<div class="container-fluid">
    
    <div class="p-2">
        <form @submit.prevent.stop="onLocationAdd">
            <div class="row">
                <div class="col">
                    <div class="form-floating">
                        <input type="text" class="form-control" v-model="locationToAdd.name" required/>
                        <label for="floatingInput">Название</label>
                    </div>
                </div>
                <div class="col">
                    <div class="form-floating">
                        <input type="text" class="form-control" v-model="locationToAdd.address" required/>
                        <label for="floatingInput">Адрес</label>
                    </div>
                </div>
                <div class="col">
                    <div class="form-floating">
                        <input type="number" class="form-control" v-model="locationToAdd.capacity" required/>
                        <label for="floatingInput">Вместимость</label>
                    </div>
                </div>
                <div class="col-auto">
                    <button class="btn btn-primary">Добавить</button>
                </div>
            </div>
        </form>
    </div>
    
    <div class="modal fade" id="editLocationModal" tabindex="-1">
        <div class="modal-dialog">
            <div class="modal-content">
            <div class="modal-header">
                <h1 class="modal-title fs-5" id="exampleModalLabel">Редактировать</h1>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div class="modal-body">
                <div class="row">
                    <div class="col">
                        <div class="form-floating">
                            <input type="text" class="form-control" v-model="locationToEdit.name"/>
                            <label for="floatingInput">Название</label>
                        </div>
                    </div>
                    <div class="col">
                        <div class="form-floating">
                            <input type="text" class="form-control" v-model="locationToEdit.address"/>
                            <label for="floatingInput">Адрес</label>
                        </div>
                    </div>
                    <div class="col">
                        <div class="form-floating">
                            <input type="number" class="form-control" v-model="locationToEdit.capacity"/>
                            <label for="floatingInput">Вместимость</label>
                        </div>
                    </div>
                </div>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
                <button type="button" class="btn btn-primary" data-bs-dismiss="modal" @click="onUpdateLocation">Сохранить</button>
            </div>
            </div>
        </div>
    </div>

    <div class="container mt-3">
        <div class="mb-3">
            <label for="searchInput" class="form-label">
                Поиск по локациям:
            </label>

            <input
                id="searchInput"
                type="text"
                class="form-control"
                v-model="searchText"
                placeholder="Введите название или адрес локации"
            >
        </div>
    </div>

    <div v-if="!loading && filteredLocations.length === 0">
        Локации не найдены.
    </div>

    <div v-if="loading">Гружу...</div>
    <div>
        <div v-for="item in filteredLocations" :key="item.id" class="location-item">
            <div class="location-info">
                <h5 class="location-title">{{ item.name }}</h5>

                <div class="location-details">
                    <div>
                        <span class="detail-label">Адрес</span>
                        <span>{{ item.address }}</span>
                    </div>

                    <div>
                        <span class="detail-label">Вместимость</span>
                        <span>{{ item.capacity }} чел.</span>
                    </div>
                </div>
            </div>
            <div class="location-actions">
                <button class="btn btn-success"
                    @click="onLocationEditClick(item)"
                    data-bs-toggle="modal" 
                    data-bs-target="#editLocationModal">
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
.location-item {
    padding: 15px;
    margin: 10px 0;
    border: 1px solid silver;
    border-radius: 8px;
    display: grid;
    grid-template-columns: 1fr auto;
    gap: 15px;
    align-items: center;
}

.location-title {
    margin-bottom: 10px;
}

.location-details {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 10px;
    padding: 15px;
    background-color: #f8f9fa;
    border-radius: 8px;
}

.location-details > div {
    display: flex;
    flex-direction: column;
}

.detail-label {
    color: #777;
    font-size: 13px;
}

.location-actions {
    display: flex;
    gap: 8px;
}
</style>
