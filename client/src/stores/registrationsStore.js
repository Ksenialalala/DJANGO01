
import axios from 'axios';
import { defineStore } from 'pinia';
import { ref, watch, onBeforeMount } from 'vue';

const useRegistrationsStore = defineStore('RegistrationsStore', () => {
    const registrations = ref([]);
    const events = ref([]);

    const stats = ref({
        count: 0,
        created: 0,
        confirmed: 0,
        cancelled: 0,
        completed: 0
    });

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

    async function fetchStats() {
        const r = await axios.get('/api/registrations/stats/', {
            params: {
                event: selectedEvent.value,
                status: selectedStatus.value
            }
        });

        console.log(r.data);

        stats.value = r.data;
    }

    async function changeStatus(registration, status) {
        await axios.patch(`/api/registrations/${registration.id}/`, {
            status: status
        });

        registration.status = status;
        await fetchRegistrations();
        await fetchStats();
    }

    watch(selectedEvent, () => {
        fetchRegistrations();
        fetchStats();
    });

    watch(selectedStatus, () => {
        fetchRegistrations();
        fetchStats();
    });

    onBeforeMount(() => {
        fetchEvents();
        fetchRegistrations();
        fetchStats();
    });

    return {
        registrations,
        events,
        selectedEvent,
        selectedStatus,
        statuses,
        loading,
        stats,
        fetchEvents,
        fetchRegistrations,
        fetchStats,
        changeStatus
    };
});

export default useRegistrationsStore;
