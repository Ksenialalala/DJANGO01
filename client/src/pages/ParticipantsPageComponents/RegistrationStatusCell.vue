
<script setup>
import { Notyf } from 'notyf';
import useRegistrationsStore from '@/stores/registrationsStore';

const notyf = new Notyf();

const props = defineProps({
    registration: {
        required: true,
    },
    statuses: {
        required: true,
    }
});

const registrationsStore = useRegistrationsStore();

async function onStatusChange(status) {
    const result = await registrationsStore.changeStatus(props.registration, status);
    if (result) {
        notyf.success({
            duration: 1000,
            message: 'Статус регистрации успешно изменён',
            position: {
                x: 'right',
                y: 'top',
            },
        });
    } else {
        notyf.error({
            duration: 2000,
            message: 'Пожалуйста, пройдите двойную аутентификацию',
            position: {
                x: 'right',
                y: 'top',
            },
        });
    }
}
</script>

<template>
    <select
        class="form-select"
        :value="registration.status"
        @change="onStatusChange($event.target.value)"
    >
        <option v-for="s in statuses" :key="s.value" :value="s.value">
            {{ s.title }}
        </option>
    </select>
</template>

<style scoped></style>
