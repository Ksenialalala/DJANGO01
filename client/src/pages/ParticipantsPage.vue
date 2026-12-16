
<script setup>
import { storeToRefs } from 'pinia';
import { computed, ref } from 'vue';
import useRegistrationsStore from '@/stores/registrationsStore';
import RegistrationStatusCell from './ParticipantsPageComponents/RegistrationStatusCell.vue';
import DownloadRegistrationsWord from './ParticipantsPageComponents/DownloadRegistrationsWord.vue';

const registrationsStore = useRegistrationsStore();

const {
    registrations,
    events,
    selectedEvent,
    selectedStatus,
    statuses,
    loading,
    stats
} = storeToRefs(registrationsStore);

const searchText = ref('');

const filteredRegistrations = computed(() => {
    return registrations.value.filter(r => {
        return (
            (r.last_name || '').toLowerCase().includes(searchText.value.toLowerCase()) ||
            (r.first_name || '').toLowerCase().includes(searchText.value.toLowerCase()) ||
            (r.event_title || '').toLowerCase().includes(searchText.value.toLowerCase())
        );
    });
});
</script>

<template>
    <div class="container mt-3">

        <div class="mb-3">
            <label for="searchInput" class="form-label">
                Поиск по регистрациям:
            </label>

            <input
                id="searchInput"
                type="text"
                class="form-control"
                v-model="searchText"
                placeholder="Введите фамилию, имя или название мероприятия"
            >
        </div>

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

        <div class="mb-3">
            <DownloadRegistrationsWord />
        </div>

        <div class="card mb-3">
            <div class="card-body">
                <h5 class="card-title">Статистика регистраций</h5>

                <p class="mb-1">
                    Всего регистраций: {{ stats.count }}
                </p>

                <p class="mb-1">
                    Созданных регистраций: {{ stats.created }}
                </p>

                <p class="mb-1">
                    Подтверждённых регистраций: {{ stats.confirmed }}
                </p>

                <p class="mb-0">
                    Отменённых регистраций: {{ stats.cancelled }}
                </p>

                <p class="mb-0">
                    Завершённых регистраций: {{ stats.completed }}
                </p>

            </div>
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
                <tr v-for="r in filteredRegistrations" :key="r.id">
                    <td>{{ r.last_name }}</td>
                    <td>{{ r.first_name }}</td>
                    <td>{{ r.event_title }}</td>

                    <td style="padding: 1px; position: relative;">
                        <RegistrationStatusCell
                            :registration="r"
                            :statuses="statuses"
                        />
                    </td>
                </tr>
            </tbody>
        </table>

        <div v-if="!loading && filteredRegistrations.length === 0">
            Регистрации не найдены.
        </div>

    </div>
</template>

<style>
</style>
