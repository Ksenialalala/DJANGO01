
<script setup>
import { storeToRefs } from 'pinia';
import useRegistrationsStore from '@/stores/registrationsStore';
import RegistrationStatusCell from './ParticipantsPageComponents/RegistrationStatusCell.vue';

const registrationsStore = useRegistrationsStore();

const {
    registrations,
    events,
    selectedEvent,
    selectedStatus,
    statuses,
    loading
} = storeToRefs(registrationsStore);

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
                <tr v-for="r in registrations" :key="r.id">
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

        <div v-if="!loading && registrations.length === 0">
            Регистрации не найдены.
        </div>

    </div>
</template>

<style>
</style>
