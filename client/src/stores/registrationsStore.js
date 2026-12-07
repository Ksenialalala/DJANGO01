
import axios from 'axios';
import { defineStore } from 'pinia';
import { ref, watch, onBeforeMount } from 'vue';

const useRegistrationsStore = defineStore('RegistrationsStore', () => {
    const registrations = ref([]);
    const events = ref([]);

    const selectedEvent = ref('');
    const selectedStatus = ref('');

    const statuses = ref([
        { value: 'CREATED', title: 'Создана' },
        { value: 'CONFIRMED', title: 'Подтверждена' },
        { value: 'CANCELLED', title: 'Отменена' },
        { value: 'COMPLETED', title: 'Завершена' }
    ]);

    const loading = ref(false);

    async function fetchEvents() {
        const r = await axios.get('/api/events/');
        events.value = r.data.results || r.data;
    }

    async function fetchRegistrations() {
        loading.value = true;

        const r = await axios.get('/api/registrations/', {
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

    return {
        registrations,
        events,
        selectedEvent,
        selectedStatus,
        statuses,
        loading,
        fetchEvents,
        fetchRegistrations,
        changeStatus
    };
});

export default useRegistrationsStore;
