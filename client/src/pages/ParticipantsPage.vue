
<script setup>
import { onBeforeMount, ref, watch } from 'vue';
import axios from 'axios';

const registrations = ref([]);
const events = ref([]);
const selectedEvent = ref('');
const selectedStatus = ref('');
const loading = ref(false);

const statuses = [
    { value: 'CREATED', title: 'Создана' },
    { value: 'CONFIRMED', title: 'Подтверждена' },
    { value: 'CANCELLED', title: 'Отменена' },
    { value: 'COMPLETED', title: 'Завершена' }
];

async function fetchEvents() {
    let r = await axios.get('/api/events/');
    events.value = r.data.results || r.data;
}

async function fetchRegistrations() {
    loading.value = true;

    let r = await axios.get('/api/registrations/', {
        params: {
            event: selectedEvent.value,
            status: selectedStatus.value
        }
    });

    registrations.value = r.data.results || r.data;
    loading.value = false;
}

async function changeStatus(registration, status) {
    await axios.patch(`/api/registrations/${registration.id}/`, {
        status: status
    });

    registration.status = status;
}

watch(selectedEvent, () => {
    fetchRegistrations();
});

watch(selectedStatus, () => {
    fetchRegistrations();
});

onBeforeMount(() => {
    fetchEvents();
    fetchRegistrations();
});
</script>

<template>
    <div class="container mt-3">

        <div class="mb-3">
            <label for="eventSelect" class="form-label">
                Фильтр по мероприятию:
            </label>

            <select
                id="eventSelect"
                class="form-select"
                v-model="selectedEvent"
            >
                <option value="">Все мероприятия</option>

                <option
                    v-for="event in events"
                    :key="event.id"
                    :value="event.id"
                >
                    {{ event.title }}
                </option>
            </select>
        </div>
        <div class="mb-3">
            <label for="statusSelect" class="form-label">
                Фильтр по статусу регистрации:
            </label>

            <select
                id="statusSelect"
                class="form-select"
                v-model="selectedStatus"
            >
                <option value="">Все статусы</option>

                <option
                    v-for="status in statuses"
                    :key="status.value"
                    :value="status.value"
                >
                    {{ status.title }}
                </option>
            </select>
        </div>

        <div v-if="loading">
            Загружаю данные...
        </div>

        <table class="table table-striped">
            <thead>
                <tr>
                    <th scope="col">Фамилия</th>
                    <th scope="col">Имя</th>
                    <th scope="col">Мероприятие</th>
                    <th scope="col">Статус регистрации</th>
                </tr>
            </thead>

            <tbody>
                <tr v-for="registration in registrations" :key="registration.id">
                    <td>{{ registration.last_name }}</td>
                    <td>{{ registration.first_name }}</td>
                    <td>{{ registration.event_title }}</td>

                    <td>
                        <select
                            class="form-select"
                            :value="registration.status"
                            @change="changeStatus(registration, $event.target.value)"
                        >
                            <option
                                v-for="status in statuses"
                                :key="status.value"
                                :value="status.value"
                            >
                                {{ status.title }}
                            </option>
                        </select>
                    </td>
                </tr>
            </tbody>
        </table>

        <div v-if="!loading && registrations.length === 0">
            Регистрации не найдены.
        </div>

    </div>
</template>

<style>
</style>
