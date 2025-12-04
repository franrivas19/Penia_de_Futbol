const imageInput = document.getElementById('imageInput');
const imagePreview = document.getElementById('imagePreview');
const audioInput = document.getElementById('audioInput');
const audiosPreview = document.getElementById('audiosPreview');
const compareBtn = document.getElementById('compareBtn');
const statusText = document.getElementById('statusText');
const modelName = document.getElementById('modelName');
const modelUrl = document.getElementById('modelUrl');
const uploadImageBtn = document.getElementById('uploadImageBtn');

imageInput.addEventListener('change', function (event) {
    const file = event.target.files[0];
    if (file) {
        const reader = new FileReader();
        reader.onload = function (e) {
            imagePreview.src = e.target.result;
        };
        reader.readAsDataURL(file);
    }
});

uploadImageBtn.addEventListener('click', function () {
    const url = modelUrl.value;
    if (url){
        const img = new Image();
        img.src = url;
        img.onload = function () {
            imagePreview.src = img.src;
        };
        img.onerror = function () {
            alert('Error al cargar la imagen desde la URL. Asegúrate de que la URL sea válida.');
        };
    }
    else{
        alert('Por favor, proporciona una URL de imagen.');
    }
}
);

audioInput.addEventListener('change', function (event) {
    audiosPreview.innerHTML = '';
    const files = event.target.files;
    if (files.length > 12) {
        alert('Solo puedes subir un máximo de 12 archivos.');
        return;
    }
    for (let i = 0; i < files.length; i++) {
        const file = files[i];
        const audioElement = document.createElement('audio');
        audioElement.controls = true;
        const reader = new FileReader();
        reader.onload = function (e) {
            audioElement.src = e.target.result;
        };
        reader.readAsDataURL(file);
        audiosPreview.appendChild(audioElement);
        audiosPreview.appendChild(document.createElement('br'));
    }
});

compareBtn.addEventListener('click', async function () {
    statusText.textContent = 'Creando modelo...';
    const formData = new FormData();
    formData.append('modelName', modelName.value);
    let imageFile = imageInput.files[0];
    if (imageFile) {
        formData.append('image', imageFile);
    } else {
        alert('Por favor, sube una imagen.');
        return;
    }
    const audioFiles = audioInput.files;
    if (audioFiles.length === 0) {
        alert('Por favor, sube al menos un archivo de audio.');
        return;
    }
    for (let i = 0; i < audioFiles.length; i++) {
        formData.append('audios', audioFiles[i]);
    }
    fetch('/create_model', {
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
            statusText.textContent = 'Modelo creado con éxito';
            setTimeout(() => {
                window.location.href = '/';
            }, 2000);
        })
        .catch(err => {
            console.error(err);
            alert('Error al crear el modelo' + err);
        });

});