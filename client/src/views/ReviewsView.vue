<script setup>
import { ref, computed, onBeforeMount } from "vue";
import axios from "axios";
import useProfileStore from "@/stores/profileStore";
import { storeToRefs } from "pinia";

const profileStore = useProfileStore();
const { role, userId } = storeToRefs(profileStore);

const reviews = ref([]);
const events = ref([]);
const loading = ref(false);
const searchText = ref("");
const selectedEvent = ref("");
const selectedRating = ref("");

const reviewToAdd = ref({});
const reviewToEdit = ref({});

async function fetchReviews() {
  loading.value = true;

  const r = await axios.get("/api/reviews/");

  console.log(r.data);

  reviews.value = r.data;
  loading.value = false;
}

async function fetchEvents() {
  const r = await axios.get("/api/events/");

  console.log(r.data);

  events.value = r.data;
}

function getEventTitle(review) {
  const event = events.value.find(e => e.id === review.event);

  return event ? event.title : review.event;
}

const filteredReviews = computed(() => {
  return reviews.value.filter(review => {
    const event = events.value.find(e => e.id === review.event);
    const eventTitle = event ? event.title : "";

    const search = searchText.value.toLowerCase();

    const matchesSearch =
      (review.comment || "").toLowerCase().includes(search) ||
      (eventTitle || "").toLowerCase().includes(search);

    const matchesEvent =
      selectedEvent.value === "" ||
      review.event === Number(selectedEvent.value);

    const rating = Number(review.rating);

    let matchesRating = true;

    if (selectedRating.value === "4-5") {
      matchesRating = rating >= 4 && rating <= 5;
    } else if (selectedRating.value === "3-4") {
      matchesRating = rating >= 3 && rating < 4;
    } else if (selectedRating.value === "2-3") {
      matchesRating = rating >= 2 && rating < 3;
    } else if (selectedRating.value === "1-2") {
      matchesRating = rating >= 1 && rating < 2;
    }

    return matchesSearch && matchesEvent && matchesRating;
  });
})

const reviewsStats = computed(() => {
  return {
    total: filteredReviews.value.length,
    rating45: filteredReviews.value.filter(review =>
      Number(review.rating) >= 4 && Number(review.rating) <= 5
    ).length,
    rating34: filteredReviews.value.filter(review =>
      Number(review.rating) >= 3 && Number(review.rating) < 4
    ).length,
    rating23: filteredReviews.value.filter(review =>
      Number(review.rating) >= 2 && Number(review.rating) < 3
    ).length,
    rating12: filteredReviews.value.filter(review =>
      Number(review.rating) >= 1 && Number(review.rating) < 2
    ).length,
  };
})

async function onReviewEditClick(review) {
  reviewToEdit.value = { ...review };
}

async function onUpdateReview() {
  await axios.put(`/api/reviews/${reviewToEdit.value.id}/`, {
    ...reviewToEdit.value,
  });

  await fetchReviews();
}

async function onReviewAdd() {
  console.log(reviewToAdd.value);

  await axios.post("/api/reviews/", reviewToAdd.value);

  await fetchReviews();
}

async function onRemoveClick(review) {
  await axios.delete(`/api/reviews/${review.id}/`);

  await fetchReviews();
}

onBeforeMount(async () => {
  await fetchReviews();
  await fetchEvents();
});
</script>


<template>
  <div class="container-fluid">
    <div v-if="role === 2" class="p-2">
      <form @submit.prevent.stop="onReviewAdd">
        <div class="row">
          <div class="col">
            <div class="form-floating">
              <select class="form-select" v-model="reviewToAdd.event" required>
                <option v-for="event in events" :value="event.id">
                  {{ event.title }}
                </option>
              </select>
              <label>Мероприятие</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <input
                type="number"
                class="form-control"
                v-model="reviewToAdd.rating"
                min="1"
                max="5"
                step="0.5"
                required
              />
              <label>Оценка</label>
            </div>
          </div>

          <div class="col">
            <div class="form-floating">
              <input
                type="text"
                class="form-control"
                v-model="reviewToAdd.comment"
                required
              />
              <label>Комментарий</label>
            </div>
          </div>

          <div class="col-auto">
            <button class="btn btn-primary">Добавить</button>
          </div>
        </div>
      </form>
    </div>

    <div class="modal fade" id="editReviewModal" tabindex="-1">
      <div class="modal-dialog">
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
                  <select class="form-select" v-model="reviewToEdit.event">
                    <option v-for="event in events" :value="event.id">
                      {{ event.title }}
                    </option>
                  </select>

                  <label>Мероприятие</label>
                </div>
              </div>
            </div>

            <div class="row mt-2">
              <div class="col">
                <div class="form-floating">
                  <input
                    type="number"
                    class="form-control"
                    v-model="reviewToEdit.rating"
                    min="1"
                    max="5"
                    step="0.5"
                  />

                  <label>Оценка</label>
                </div>
              </div>

              <div class="col">
                <div class="form-floating">
                  <input
                    type="text"
                    class="form-control"
                    v-model="reviewToEdit.comment"
                  />

                  <label>Комментарий</label>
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
              @click="onUpdateReview"
            >
              Сохранить
            </button>
          </div>
        </div>
      </div>
    </div>

    <div class="container mt-3">
  <div class="mb-3">
    <label for="searchInput" class="form-label">
      Поиск по отзывам:
    </label>
    <input
      id="searchInput"
      type="text"
      class="form-control"
      v-model="searchText"
      placeholder="Введите название мероприятия или комментарий"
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
      <option v-for="event in events" :key="event.id" :value="event.id">
        {{ event.title }}
      </option>
    </select>
  </div>

  <div class="mb-3">
      <label for="ratingSelect" class="form-label">
        Фильтр по диапазону оценок:
      </label>
      <select
        id="ratingSelect"
        class="form-select"
        v-model="selectedRating"
      >
        <option value="">Все оценки</option>
        <option value="4-5">От 4 до 5</option>
        <option value="3-4">От 3 до менее 4</option>
        <option value="2-3">От 2 до менее 3</option>
        <option value="1-2">От 1 до менее 2</option>
      </select>
    </div>
  </div>

  <div class="card mb-3">
    <div class="card-body">
      <h5 class="card-title">Статистика отзывов</h5>
      <p class="mb-1">Всего отзывов: {{ reviewsStats.total }}</p>
      <p class="mb-1">Оценки от 4 до 5: {{ reviewsStats.rating45 }}</p>
      <p class="mb-1">Оценки от 3 до менее 4: {{ reviewsStats.rating34 }}</p>
      <p class="mb-1">Оценки от 2 до менее 3: {{ reviewsStats.rating23 }}</p>
      <p class="mb-0">Оценки от 1 до менее 2: {{ reviewsStats.rating12 }}</p>
    </div>
  </div>

  <div v-if="!loading && filteredReviews.length === 0">
    Отзывы не найдены.
  </div>

  <div v-if="loading">Гружу...</div>

    <div>
      <div v-for="item in filteredReviews" class="review-item">
        <div>Мероприятие: {{ getEventTitle(item) }}</div>

        <div>Оценка: {{ item.rating }}</div>

        <div>Комментарий: {{ item.comment }}</div>

        <div>Дата: {{ item.review_date }}</div>

        <button
          v-if="item.user === userId || role === 2"
          class="btn btn-success"
          @click="onReviewEditClick(item)"
          data-bs-toggle="modal"
          data-bs-target="#editReviewModal"
        >
          <i class="bi bi-pencil-fill"></i>
        </button>

        <button v-if="item.user === userId || role === 2" class="btn btn-danger" @click="onRemoveClick(item)">
          <i class="bi bi-x-circle"></i>
        </button>
      </div>
    </div>
  </div>
</template>


<style lang="scss" scoped>
.review-item {
  padding: 0.5rem;
  margin: 0.5rem 0;
  border: 1px solid silver;
  border-radius: 8px;

  display: grid;
  grid-template-columns: 1fr auto auto;
  align-content: center;
  align-items: center;
  gap: 16px;
}
</style>