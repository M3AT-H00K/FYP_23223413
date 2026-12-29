<script setup>

import { ref, computed, watch } from "vue";
import axios from "axios";
import { Line } from "vue-chartjs";

import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  CategoryScale,
  LinearScale
} from "chart.js";

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  LineElement,
  PointElement,
  CategoryScale,
  LinearScale
);

const layers = ref([]);
const modelInfo = ref("");
const trainingResults = ref("");
const epochs = ref(3);
const trainingData = ref(null);
const selectedDataset = ref(null);

watch(
  layers,
  () => {
    modelInfo.value = "";
    trainingResults.value = "";
    trainingData.value = null;
  },
  { deep: true }
);

function selectDataset(dataset) {
  selectedDataset.value = dataset;

  modelInfo.value = "";
  trainingResults.value = "";
  trainingData.value = null;
}

function addConv2D() {
  layers.value.push({
    type: "Conv2D",
    in_channels: 1,
    out_channels: 6,
    kernel_size: 5
  });
}

function addMaxPool() {
  layers.value.push({
    type: "MaxPool2D",
    kernel_size: 2
  });
}

function addFlatten() {
  layers.value.push({
    type: "Flatten"
  });
}

function addLinear() {
  layers.value.push({
    type: "Linear",
    in_features: 576,
    out_features: 10
  });
}

async function sendArchitecture() {
  try {
    const response = await axios.post(
      "http://127.0.0.1:8000/architecture",
      {
        dataset: selectedDataset.value,
        layers: layers.value
      }
    );

    modelInfo.value = response.data.model;

  } catch (error) {
    console.error("Architecture request failed:", error);

    const message =
      error.response?.data?.detail ||
      error.message ||
      "Failed to send architecture";

    alert(message);
  }
}

async function trainModel() {
  if (!selectedDataset.value) {
    trainingResults.value = "Please select a dataset before training.";
    return;
  }
  try {
    trainingResults.value = "Training...";

    const response = await axios.post(
      "http://127.0.0.1:8000/train",
      {
        dataset: selectedDataset.value,
        layers: layers.value,
        epochs: epochs.value
      }
    );

    trainingResults.value = JSON.stringify(
      response.data,
      null,
      2
    );

    trainingData.value = response.data.results;

  } catch (error) {
    console.error(error);

    trainingResults.value =
      error.response?.data?.detail
        ? JSON.stringify(error.response.data.detail, null, 2)
        : "Training failed";
  }
}

const lossChartData = computed(() => ({
  labels: trainingData.value?.history?.map(
    item => `Epoch ${item.epoch}`
  ) || [],

  datasets: [
    {
      label: "Training Loss",
      data: trainingData.value?.history?.map(
        item => item.loss
      ) || [],
      borderColor: "#e74c3c",
      tension: 0.2
    }
  ]
}));

const accuracyChartData = computed(() => ({
  labels: trainingData.value?.history?.map(
    item => `Epoch ${item.epoch}`
  ) || [],

  datasets: [
    {
      label: "Training Accuracy (%)",
      data: trainingData.value?.history?.map(
        item => item.accuracy
      ) || [],
      borderColor: "#3498db",
      tension: 0.2
    }
  ]
}));

function deleteLayer(index) {
  layers.value.splice(index, 1);

  modelInfo.value = "";
  trainingResults.value = "";
  trainingData.value = null;
}

function moveLayerUp(index) {
  if (index === 0) return;

  const layer = layers.value[index];

  layers.value.splice(index, 1);
  layers.value.splice(index - 1, 0, layer);

  modelInfo.value = "";
  trainingResults.value = "";
  trainingData.value = null;
}

function moveLayerDown(index) {
  if (index === layers.value.length - 1) return;

  const layer = layers.value[index];

  layers.value.splice(index, 1);
  layers.value.splice(index + 1, 0, layer);

  modelInfo.value = "";
  trainingResults.value = "";
  trainingData.value = null;
}

function clearWorkspace() {
  layers.value = [];

  modelInfo.value = "";
  trainingResults.value = "";
  trainingData.value = null;
}

</script>

<template>

  <div class="container">

    <div class="left-panel">

      <h2>Blocks</h2>

      <h3>Datasets</h3>

      <button @click="selectDataset('MNIST')">
        MNIST
      </button>

      <h3>CNN Layers</h3>

      <button @click="addConv2D">
        Add Conv2D
      </button>

      <button @click="addMaxPool">
        Add MaxPool
      </button>

      <button @click="addFlatten">
        Add Flatten
      </button>

      <button @click="addLinear">
        Add Linear
      </button>

      <button @click="sendArchitecture">
        Send Architecture
      </button>

      <label for="epochs">Training Epochs:</label>

      <input
        id="epochs"
        v-model.number="epochs"
        type="number"
        min="1"
        max="10"
      />

      <button @click="trainModel">
        Train Model
      </button>

      <button @click="clearWorkspace">
        Clear Workspace
      </button>

    </div>

    <div class="workspace">

      <h2>Workspace</h2>

      <div
        v-for="(layer,index) in layers"
        :key="index"
        class="layer-card"
      >

        <h3>
          {{ index + 1 }}.
          {{ layer.type }}
        </h3>

        <div class="layer-controls">

          <button
            @click="moveLayerUp(index)"
            :disabled="index === 0"
          >
            ↑
          </button>

          <button
            @click="moveLayerDown(index)"
            :disabled="index === layers.length - 1"
          >
            ↓
          </button>

          <button @click="deleteLayer(index)">
            Delete
          </button>

        </div>

        <div v-if="layer.type === 'Conv2D'">

          In Channels

          <input
            v-model.number="layer.in_channels"
            type="number"
          />

          Out Channels

          <input
            v-model.number="layer.out_channels"
            type="number"
          />

          Kernel Size

          <input
            v-model.number="layer.kernel_size"
            type="number"
          />

        </div>

        <div v-if="layer.type === 'MaxPool2D'">

          Kernel Size

          <input
            v-model.number="layer.kernel_size"
            type="number"
          />

        </div>

        <div v-if="layer.type === 'Linear'">

          In Features

          <input
            v-model.number="layer.in_features"
            type="number"
          />

          Out Features

          <input
            v-model.number="layer.out_features"
            type="number"
          />

        </div>

      </div>

    </div>

    <div class="info-panel">

      <h2>Info</h2>

      <h3>Selected Dataset</h3>

      <p>
        {{ selectedDataset || "No dataset selected" }}
      </p>

      <h3>Generated Model</h3>
      <pre>{{ modelInfo }}</pre>
      <h3>
        Training Results
      </h3>

      <pre>
      {{ trainingResults }}
      </pre>

      <div v-if="trainingData">

      <h3>Training Loss</h3>

      <Line :data="lossChartData" />

      <h3>Training Accuracy</h3>

      <Line :data="accuracyChartData" />

      <h3>Testing Results</h3>

      <p>
        Test Accuracy:
        {{ trainingData.test_accuracy }}%
      </p>

      <p>
        Training Device:
        {{ trainingData.device }}
      </p>

    </div>
      <p>
        Layer Count:
        {{ layers.length }}
      </p>

    </div>

  </div>

</template>

<style>

.container{
  display:flex;
  height:100vh;
}

.left-panel{
  width:20%;
  border-right:1px solid black;
  padding:20px;
}

.workspace{
  width:55%;
  padding:20px;
}

.info-panel{
  width:25%;
  border-left:1px solid black;
  padding:20px;
}

button{
  display:block;
  margin-bottom:10px;
}

.layer-card{
  border:1px solid gray;
  padding:10px;
  margin-bottom:10px;
}

input{
  display:block;
  margin-bottom:8px;
}

.info-panel {
  width: 25%;
  border-left: 1px solid black;
  padding: 20px;
  overflow-y: auto;
  overflow-x: hidden;
  box-sizing: border-box;
}

.info-panel pre {
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}

.info-panel canvas {
  max-width: 100%;
}

.layer-controls {
  display: flex;
  gap: 8px;
  margin-bottom: 12px;
}

.layer-controls button {
  padding: 4px 10px;
  cursor: pointer;
}

.layer-controls button:disabled {
  opacity: 0.4;
  cursor: not-allowed;
}

</style>