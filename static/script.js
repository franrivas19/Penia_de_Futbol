
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
      navigator.serviceWorker.register('/static/service-worker.js')
        .then((registration) => {
          console.log('Service Worker registrado con éxito:', registration);
        })
        .catch((error) => {
          console.log('Error al registrar el Service Worker:', error);
        });
    });
  } else {
    console.log('El navegador no soporta Service Workers.');
  }
  
let recorder, audioBlob;

// Elementos de la interfaz
const recordBtn = document.getElementById('recordBtn');
const compareBtn = document.getElementById('compareBtn');
const audioInput = document.getElementById('audioInput');
const recordPreview = document.getElementById('recordPreview');
const audioPreview = document.getElementById('audioPreview');
const modelSelect = document.getElementById('modelSelect');
const statusText = document.getElementById('statusText');
const result = document.getElementById('result');

recordBtn.addEventListener('click', async () => {
    if (recorder && recorder.state === 'recording') {
        // Detener la grabación
        recorder.stop();
        recordBtn.textContent = 'Grabar';
        return;
    }

    try {
        // Solicitar permiso para acceder al micrófono
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const mediaRecorder = new MediaRecorder(stream);
        let chunks = [];

        // Recoger datos grabados
        mediaRecorder.ondataavailable = (e) => chunks.push(e.data);

        // Acción al detener la grabación
        mediaRecorder.onstop = () => {
            // Crear un Blob a partir de los datos grabados
            audioBlob = new Blob(chunks, { type: 'audio/wav' });

            // Generar una URL para el Blob y asignarla al reproductor
            const audioURL = URL.createObjectURL(audioBlob);
            recordPreview.src = audioURL; // Asignar la URL al elemento de audio
            recordPreview.load(); // Cargar la nueva URL
            audioPreview.style.display = 'none';
            recordPreview.style.display = 'block';
            

            // Cambiar el estado visual y habilitar el botón de comparación
            statusText.textContent = 'Grabación completada. Ahora puedes comparar.';
            compareBtn.disabled = false;
        };

        // Iniciar la grabación
        mediaRecorder.start();
        recorder = mediaRecorder;
        recordBtn.textContent = 'Detener';
        statusText.textContent = 'Grabando...';
    } catch (err) {
        console.error('Error al acceder al micrófono:', err);
        statusText.textContent = 'Error al acceder al micrófono.';
    }
});

// Vista previa del archivo de audio subido
audioInput.addEventListener('change', () => {
    const file = audioInput.files[0];
    if (file) {
        const audioURL = URL.createObjectURL(file);
        const audioPreview = document.getElementById('audioPreview');
        audioPreview.src = audioURL;
        audioPreview.load();
        statusText.textContent = 'Archivo de audio cargado. Ahora puedes comparar.';
        compareBtn.disabled = false;
        recordPreview.style.display = 'none';
        audioPreview.style.display = 'block';
    }
});

// Seleccionar modelo al hacer clic en un elemento del carrusel
function selectModel(element) {
    // Eliminar la clase "selected" de todos los elementos
    const items = document.querySelectorAll('.carousel-item');
    items.forEach(item => item.classList.remove('selected'));

    // Agregar la clase "selected" al elemento pulsado
    element.classList.add('selected');

    // Obtener el valor del modelo seleccionado
    const modelId = element.getAttribute('data-value');
    console.log(`Modelo seleccionado: ${modelId}`);

    // Sincronizar el <select> con el modelo seleccionado
    const selectElement = document.getElementById('modelSelect');
    selectElement.value = element.textContent.trim(); // Usar el nombre del modelo como valor
}

// Subir archivo o grabación al servidor
compareBtn.addEventListener('click', () => {
    const formData = new FormData();
    const selectedModel = modelSelect.value;

    const result_p = document.getElementById('result');
    result_p.textContent = 'Comparando...';

    if (audioBlob) {
        formData.append('audio', audioBlob, 'grabacion.wav');
    } else if (audioInput.files.length > 0) {
        formData.append('audio', audioInput.files[0]);
    } else {
        alert('Por favor, graba o sube un archivo de audio.');
        return;
    }

    formData.append('model', selectedModel);

    fetch('/upload', {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert(data.error);
                return;
            }
            result.textContent = `Similitud: ${data.similarity.toFixed(2)}%`;
        })
        .catch(err => {
            console.error(err);
            alert('Error al comparar el audio.');
        });
});
