<script setup>
import { onMounted } from 'vue';

onMounted(async () => {
    const response = await fetch('/scores.json')

    if (!response.ok) {
        throw new Error(`Could not load scores: ${response.status}`)
    }

    const data = await response.json()
    var scores = data.score

    console.log(scores)
})
</script>

<template>

</template>