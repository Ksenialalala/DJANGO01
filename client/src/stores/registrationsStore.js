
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

        stats.value = r.data;
    }

    
    async function downloadWord() {
        try {
            const r = await axios.get('/api/registrations/generate-word/', {
                params: {
                    event: selectedEvent.value,
                    status: selectedStatus.value
                },
                responseType: 'blob'
            });

            const url = window.URL.createObjectURL(new Blob([r.data]));
            const link = document.createElement('a');

            link.href = url;
            link.setAttribute('download', 'Регистрации.docx');

            document.body.appendChild(link);
            link.click();
            link.remove();

            window.URL.revokeObjectURL(url);

            return true;
        } catch (error) {
            return false;
        }
    }


    
    async function changeStatus(registration, status) {
        let result = false;

        try {
            await axios.patch(`/api/registrations/${registration.id}/`, {
                status: status
            });

            result = true;

            registration.status = status;
            await fetchRegistrations();
            await fetchStats();

        } catch (error) {
            result = false;
        }

        return result;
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
        changeStatus,
        downloadWord
    };
});

export default useRegistrationsStore;
