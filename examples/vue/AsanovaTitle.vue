<script setup>
import "@johnmorrisdotca/asanova";

defineProps({ title: String, kana: String });
</script>

<template>
  <h1>{{ title }}</h1>
  <p>{{ kana }}</p>
</template>

<style scoped>
h1,
p {
  font-family: Asanova, sans-serif;
  font-synthesis: none;
}

h1 {
  font-weight: 700;
}
</style>
