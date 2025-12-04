let recorder, audioBlob;

// Elementos de la interfaz
const recordBtn = document.getElementById('recordBtn');
const compareBtn = document.getElementById('compareBtn');
const audioInput = document.getElementById('audioInput');
const recordPreview = document.getElementById('recordPreview');
const audioPreview = document.getElementById('audioPreview');
const statusText = document.getElementById('statusText');
const resultImg = document.getElementById('resultImg');
const resultText = document.getElementById('resultText');
const resultImg2 = document.getElementById('resultImg2');
const resultText2 = document.getElementById('resultText2');
const resultImg3 = document.getElementById('resultImg3');
const resultText3 = document.getElementById('resultText3');

const divResult1 = document.getElementById('result1');
const divResult2 = document.getElementById('result2');
const divResult3 = document.getElementById('result3');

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
            statusText.textContent = 'Grabación completada. Ahora puedes buscar a quién estás imitando.';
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
        statusText.textContent = 'Archivo de audio cargado. Ahora puedes buscar a quién estás imitando.';
        compareBtn.disabled = false;
        recordPreview.style.display = 'none';
        audioPreview.style.display = 'block';
    }
});



// Subir archivo o grabación al servidor
compareBtn.addEventListener('click', () => {

    const result_p = document.getElementById('result');
    let sec = 0;    
    // Mostrar animación de "Buscando..." hasta que lleguen los resultados
    result_p.textContent = 'Buscando...';
    let intervalId = setInterval(() => {
        let puntos = (sec % 3) + 1;
        let puntosText = 'Buscando' + '.'.repeat(puntos);
        result_p.textContent = puntosText;
        sec++;
    }, 1000);
    const formData = new FormData();
    if (audioBlob) {
        formData.append('audio', audioBlob, 'grabacion.wav');
    } else if (audioInput.files.length > 0) {
        formData.append('audio', audioInput.files[0]);
    } else {
        alert('Por favor, graba o sube un archivo de audio.');
        return;
    }

    fetch('/voice_search', {
        method: 'POST',
        body: formData
    })
        .then(response => response.json())
        .then(data => {
            if (data.error) {
                alert(data.error);
                return;
            }
            console.log(data);

            const img = data.imagen;
            const nombre = data.nombre;
            const similarity = data.similitud.toFixed(2);

            const img2 = data.segunda_imagen;
            const nombre2 = data.segundo_nombre;
            const similarity2 = data.segunda_similitud.toFixed(2);

            const img3 = data.tercer_imagen;
            const nombre3 = data.tercer_nombre;
            const similarity3 = data.tercer_similitud.toFixed(2);

            resultImg.src = img;
            resultImg.alt = nombre;
            resultText.textContent = `${nombre} con un ${similarity}% de similitud`;

            resultImg2.src = img2;
            resultImg2.alt = nombre2;
            resultText2.textContent = `${nombre2} con un ${similarity2}% de similitud`;

            resultImg3.src = img3;
            resultImg3.alt = nombre3;
            resultText3.textContent = `${nombre3} con un ${similarity3}% de similitud`;

            console.log(similarity);
            console.log(similarity2);
            console.log(similarity3);


            divResult1.style.display = similarity == 0.00 ? 'none' : 'block';
            divResult2.style.display = similarity2 == 0.00 ? 'none' : 'block';
            divResult3.style.display = similarity3 == 0.00 ? 'none' : 'block';

            if (similarity == 0.00 && similarity2 == 0.00 && similarity3 == 0.00) {
                alert('No se ha encontrado ningún resultado.');
                return;
            }
            
            result_p.innerHTML = '';
            intervalId = clearInterval(intervalId);
            result_p.textContent = 'Resultados:';

        })
        .catch(err => {
            console.error(err);
            alert('Error al buscar el modelo.');
        });
});
