<script setup>
</script>

<template>
  <div class="home-container">
    <div class="home-main">
      <div class="home-info">
        <h1>Регистрируйся на мероприятия</h1>

        <p class="home-description">
          Находите интересные события, участвуйте
          в них и будьте в курсе всего самого интересного!
        </p>

        <router-link to="/events" class="btn btn-primary">
          Перейти к мероприятиям
        </router-link>
      </div>

      <div class="home-image">
        <img src="http://127.0.0.1:8000/media/library/library_events.jpg" alt="Мероприятие">
      </div>
    </div>

    <div class="home-benefits">
      <div class="benefit-item">
        <i class="bi bi-calendar-event"></i>
        <span>Актуальные мероприятия</span>
      </div>

      <div class="benefit-item">
        <i class="bi bi-lightning"></i>
        <span>Быстрая регистрация</span>
      </div>

      <div class="benefit-item">
        <i class="bi bi-person-check"></i>
        <span>Удобный личный кабинет</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.home-container {
  padding: 30px;
  margin: 10px 0;
}

.home-main {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
  align-items: center;
  min-height: 400px;
}

.home-info {
  padding: 20px;
}

.home-info h1 {
  font-size: 42px;
  font-weight: 700;
  margin-bottom: 20px;
  color: #172554;
}

.home-description {
  font-size: 20px;
  color: #495579;
  margin-bottom: 25px;
}

.home-image img {
  width: 100%;
  max-width: 550px;
  max-height: 350px;
  object-fit: cover;
  border-radius: 12px;
}

.home-benefits {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 15px;
  margin-top: 40px;
  padding-top: 25px;
  border-top: 1px solid #dee2e6;
}

.benefit-item {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  color: #495579;
  font-size: 16px;
}

.benefit-item i {
  font-size: 28px;
  color: #0d6efd;
}

</style>
