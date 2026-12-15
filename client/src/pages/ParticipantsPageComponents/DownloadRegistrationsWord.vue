
<script setup>
import { Notyf } from 'notyf';
import useRegistrationsStore from '@/stores/registrationsStore';

const notyf = new Notyf();

const registrationsStore = useRegistrationsStore();

async function onDownload() {
    const result = await registrationsStore.downloadWord();

    if (result) {
        notyf.success({
            duration: 1000,
            message: 'Документ Word успешно скачан',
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
    <button
        class="btn btn-primary"
        @click="onDownload"
    >
        Скачать Word
    </button>
</template>

<style scoped></style>
